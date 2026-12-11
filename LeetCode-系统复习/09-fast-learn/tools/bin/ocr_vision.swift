import Foundation
import Vision
import AppKit

// 用法: ocr <图片路径...>
// 用 macOS 自带 Vision 框架做中文 OCR，无需安装 tesseract

let args = Array(CommandLine.arguments.dropFirst())
if args.isEmpty {
    FileHandle.standardError.write("usage: ocr <img> [img...]\n".data(using: .utf8)!)
    exit(1)
}

func slice(_ cg: CGImage, _ y: Int, _ h: Int) -> CGImage? {
    let hh = min(h, cg.height - y)
    return cg.cropping(to: CGRect(x: 0, y: y, width: cg.width, height: hh))
}

func ocrImage(_ cg: CGImage) -> [String] {
    var out: [String] = []
    let sem = DispatchSemaphore(value: 0)
    let req = VNRecognizeTextRequest { r, _ in
        guard let obs = r.results as? [VNRecognizedTextObservation] else { sem.signal(); return }
        // 按 y 从上到下排序，保证阅读顺序
        let rows = obs.compactMap { o -> (CGFloat, String)? in
            guard let t = o.topCandidates(1).first else { return nil }
            return (1.0 - o.boundingBox.midY, t.string)
        }.sorted { $0.0 < $1.0 }
        out = rows.map { $0.1 }
        sem.signal()
    }
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["zh-Hans", "en-US"]
    req.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    do { try handler.perform([req]) } catch { }
    sem.wait()
    return out
}

func ocr(_ path: String) -> String {
    guard let img = NSImage(contentsOfFile: path),
          let tiff = img.tiffRepresentation,
          let bmp = NSBitmapImageRep(data: tiff),
          let cg = bmp.cgImage else { return "<<读图失败>>" }

    let tile = 1600, overlap = 160
    if cg.height <= tile + 200 { return ocrImage(cg).joined(separator: "\n") }

    var all: [String] = []
    var y = 0
    while y < cg.height {
        if let sub = slice(cg, y, tile) { all.append(contentsOf: ocrImage(sub)) }
        y += tile - overlap
        if y >= cg.height { break }
    }
    // 去掉重叠区可能产生的重复行
    var dedup: [String] = []
    for line in all {
        if dedup.count >= 2 && dedup.suffix(2).contains(line) { continue }
        dedup.append(line)
    }
    return dedup.joined(separator: "\n")
}

for p in args {
    print("<<<FILE:\((p as NSString).lastPathComponent)>>>")
    print(ocr(p))
    print("<<<END>>>")
}
