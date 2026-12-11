const state = {
  manifest: null,
  searchIndex: null,
  searchPromise: null,
  currentPath: null,
  currentAnchor: null,
  flatDocs: [],
  linkIndex: null,
  searchResults: [],
  activeSearchIndex: -1,
  lastOpened: readLastOpened(),
  reviewActive: false,
  reviewFilter: "due",
  reviewQuery: "",
  reviewPriority: "all",
  reviewDifficulty: "all",
  factBank: null,
  factBankPromise: null,
  factBankRequest: 0,
  analysisExperiments: null,
  analysisExperimentsPromise: null,
  bankActive: false,
  bankView: "official",
  bankGroup: "all",
  bankQuery: "",
  bankDifficulty: "all",
  bankStage: 1,
  bankHandoff: 3,
  bankMode: "read",
  bankEvidenceNotice: null,
  bankBlindAttemptNew: false,
  bankDetailActive: false,
};

const elements = {
  content: document.querySelector("#content"),
  sidebarNav: document.querySelector("#sidebar-nav"),
  sidebar: document.querySelector("#sidebar"),
  sidebarToggle: document.querySelector("#sidebar-toggle"),
  sidebarClose: document.querySelector("#sidebar-close"),
  sidebarScrim: document.querySelector("#sidebar-scrim"),
  tocNav: document.querySelector("#toc-nav"),
  tocPanel: document.querySelector("#toc-panel"),
  searchTrigger: document.querySelector("#search-trigger"),
  searchOverlay: document.querySelector("#search-overlay"),
  searchBackdrop: document.querySelector("#search-backdrop"),
  searchInput: document.querySelector("#search-input"),
  searchClose: document.querySelector("#search-close"),
  searchResults: document.querySelector("#search-results"),
  searchMeta: document.querySelector("#search-meta span:last-child"),
  themeToggle: document.querySelector("#theme-toggle"),
  revisionLabel: document.querySelector("#revision-label"),
  buildLabel: document.querySelector("#build-label"),
};

const BANK_EVIDENCE_STORAGE_KEY = "algorithm-site-bank-evidence-v1";
const BANK_EVIDENCE_SAVE_DELAY = 350;
const BANK_EVIDENCE_BACKUP_SCHEMA_VERSION = 1;
const BANK_EVIDENCE_IMPORT_MAX_BYTES = 10 * 1024 * 1024;
const BLIND_COMPARISON_SCHEMA_VERSION = 2;
const BANK_RECALL_SCHEMA_VERSION = 2;
const MIN_COMPARISON_TEXT_LENGTH = 8;
const bankEvidenceSaveTimers = new Map();

const HANDOFFS = [
  {
    index: "01",
    stage: "阶段 1",
    stageTitle: "原题事实",
    title: "只读题目真正写了什么",
    question: "我刚打开题，题目到底给了我什么，要我交回什么？",
    whyNow: "手里只有题面文字，连哪些事实重要都还不知道，所以现在只能先收集有来源的事实。",
    paper: "先遮住数据范围、标签和题解；圈出返回要求；分栏抄输入、输出、保证、禁止、示例和未知；脑中冒出的方法只记成“记忆候选”。",
    evidence: "一份每条都能指回原句的题目事实表。",
    only: "题目明确写了什么，以及我此刻真实知道和不知道什么。",
    cannot: "一个普通人应该按什么顺序动手，更不知道哪类算法方向合适。",
    nextQuestion: "拿着这些对象，我第一步先做什么？",
    nextEvidence: "一条按时间可执行的人话过程。",
    returnTo: "原句，逐字检查输入、输出、返回形式、保证和禁止。",
    blocked: "具体方法名、结构名、复杂度结论，或题目没有写出的条件。",
  },
  {
    index: "02",
    stage: "阶段 2",
    stageTitle: "人话扩写",
    title: "先照抄原句，再扩成普通人能执行的动作",
    question: "我先照抄哪一句原题，里面的代词、方向和时间点分别指向谁？",
    whyNow: "题目事实已经分开，但如果先把原句概括成“核心过程”，后面的动作就会失去原句依据；现在只能先逐句扩写。",
    paper: "关键原句先照抄，不能先概括；逐个写清所指、执行者手里有什么、第一步、重复动作、停止条件、交回内容、忽略后的具体错误和来源，最后才合成过程。",
    evidence: "每条关键原句都有可核对的九项记录，并且全部记录合成一条另一个人能按时间演完的人话。",
    only: "原句里的动作怎样按顺序发生，以及每个条件防住了什么具体错误。",
    cannot: "值、位置和身份是否已经分清，也不知道哪一刻答案真的确定。",
    nextQuestion: "这里面谁是一个独立对象，值和位置怎样分开？",
    nextEvidence: "两个值相同但位置不同的最小身份证据。",
    returnTo: "原句，检查被漏掉的动作、身份、顺序或停止条件。",
    blocked: "优化理由、答案确定时刻、具体结构名，或题面没有保证的规则。",
  },
  {
    index: "03",
    stage: "阶段 3",
    stageTitle: "对象",
    title: "先分清谁有独立身份",
    question: "两个看起来一样的值，到底算同一个东西，还是两个不同位置上的对象？",
    whyNow: "人话过程已经能执行，但里面同时出现值和位置；如果身份混在一起，后面就无法保留正确答案。",
    paper: "把两个相同的值分别写在两个位置或时间下，再填七列对象表：对象、值和状态、身份依据、位置或时间、从何时有效到何时失效、关系、最终结果。",
    evidence: "每个对象的身份、位置、有效期、关系和结果归属，并且相同值不会被误合并。",
    only: "哪些信息必须跟着对象一起保留，哪些值可以相同但身份不同。",
    cannot: "一个普通人按什么顺序把对象走完，也不知道答案在何时确定。",
    nextQuestion: "照最直接的人类办法，第一眼先处理谁，接着处理谁？",
    nextEvidence: "一个最小但完整例子的逐行手算。",
    returnTo: "人话扩写，确认某条结果到底绑定在哪个对象、哪个位置上。",
    blocked: "代码容器、结构选择、优化结论，或没有身份证据就填写对象表。",
  },
  {
    index: "04",
    stage: "阶段 3",
    stageTitle: "慢过程",
    title: "走一遍最笨但正确的过程",
    question: "我现在到底按什么顺序执行，才能亲手得到正确答案？",
    whyNow: "对象已经分清，但它们还没有在时间上真正动起来，任何高效方向都还没有可比较的过程。",
    paper: "选一个最小但完整的例子，逐行写“看见谁 -> 处理谁 -> 做什么 -> 什么变了 -> 为什么继续”。",
    evidence: "一条能换例子复走的人工过程，而不是只有输入和输出。",
    only: "最直接的办法怎样得到正确答案，以及哪些对象在过程中参与。",
    cannot: "哪份工作重复得太多，也不知道答案在哪一刻成为确定结果。",
    nextQuestion: "过程里第一次真正变化的是谁，答案什么时候确定？",
    nextEvidence: "谁发生变化、触发事件、变化前、变化后、答案确定时刻，以及为什么不是更早或更晚。",
    returnTo: "对象表和最小例子；例子太大就缩小，看不到关系就补一个会触发关系的对象。",
    blocked: "优化理由、最终结构、用输入输出摘要代替演算，或用“然后算法会……”补步骤。",
  },
  {
    index: "05",
    stage: "阶段 3",
    stageTitle: "第一次变化",
    title: "找出第一次变化与答案确定时刻",
    question: "哪一刻哪个对象从什么状态变成什么状态，答案为什么从这一刻开始确定？",
    whyNow: "完整过程刚走完，第一次停止、写入或候选成立的动作现在才真实可见。",
    paper: "在过程记录里圈出第一次变化，写清谁发生变化、触发事件、变化前、变化后、答案确定时刻，以及为什么不是更早或更晚。",
    evidence: "第一次状态变化和答案确定时刻，并且能指回原题保证。",
    only: "过程里第一次发生了什么，哪个事件让答案成为确定结果。",
    cannot: "这份慢是否超预算，也不能回答应该保存什么或采用什么结构。",
    nextQuestion: "这种慢过程在最坏输入上大约要重复多少次？",
    nextEvidence: "完整约束、最坏输入形状和逐轮操作预算。",
    returnTo: "交接 4 的人工过程；如果答案时刻依赖题目保证，再回交接 1 核对原句。",
    blocked: "保存方案、最终结构或优化结论。",
  },
  {
    index: "06",
    stage: "阶段 4",
    stageTitle: "数据范围",
    title: "计算慢过程预算，降级方法记忆",
    question: "这份慢过程在最坏输入上会重复多少次，哪些复杂度家族先不能稳定承受，哪些方向只能先算待验证？",
    whyNow: "没有完整人工过程就没有资格数重复；现在过程已经走通，才第一次能估算它的代价，也才可能把脑中的方法记忆降级成待验证方向。",
    paper: "抄全约束，选最坏输入，数一轮核心动作并乘轮数；把官方约束、自己的预算和排除的复杂度家族分栏写。冒出方法记忆时，另写“待验证方向”并补齐六项证据。",
    evidence: "有来源的数据约束、自己的操作预算、被排除的复杂度家族，以及未获证明资格的待验证方向。",
    only: "哪些量级不能稳定承受最坏输入，以及方法记忆可能想消除哪份重复工作。",
    cannot: "具体应该保存什么，也不能替人宣布任何实现方向；待验证方向仍没有选择资格。",
    nextQuestion: "带着这份代价重看同一条过程，哪份信息真的被重复读取、过期、复用或必须保序？",
    nextEvidence: "同一条人工过程上的最小重复、失效、复用或顺序证据。",
    returnTo: "交接 4 和交接 5；没有过程就回去手算，没有答案时刻就先补第一次变化。",
    blocked: "待验证区外的裸方法名、六项不全的记忆候选、把待验证方向当结论，或用“看到某个范围就选某种做法”的暗号。",
  },
  {
    index: "07",
    stage: "阶段 5",
    stageTitle: "第二次变化",
    title: "证明哪份信息会重复或失效",
    question: "新事件到来后，哪些历史会被再次读取，哪批对象同时失效，哪条顺序不能乱？",
    whyNow: "预算已经说明慢过程可能太贵，但还没有回到过程里证明哪份工作真的重复。",
    paper: "回到同一条人工过程，用最小例子分别寻找重复查询、候选失效、子问题复用和顺序约束，再把现象翻译成查询、加入、删除、取极值或保序等操作。",
    evidence: "四类现象的发生状态、最小证据，以及未来必须支持的操作。",
    only: "未来需要读什么、何时可以丢弃、加入与结算必须遵守什么顺序。",
    cannot: "哪个具体容器承担这些操作，也不能提前写完整伪代码或代码。",
    nextQuestion: "哪些候选能承担这些操作，另一个熟悉方向为什么不够？",
    nextEvidence: "至少一个方向的支持、缺口、失效条件、时间空间代价。",
    returnTo: "交接 4 的同一段人工过程；没有预算依据则回交接 6。",
    blocked: "具体容器名、完整伪代码，或没有最小证据就宣布“暴力太慢，所以优化”。",
  },
  {
    index: "08",
    stage: "阶段 6",
    stageTitle: "方向确认",
    title: "比较候选并写出完整因果链",
    question: "哪个候选真正承担了交接 7 的操作，另一个候选在哪个条件下失效？",
    whyNow: "操作需求第一次具体到可以比较；在此之前，任何方法名都只是记忆或猜测。",
    paper: "把每个真实候选写成“支持什么、缺什么、何时失效、代价多少”，再写一句从重复劳动、预算、操作到选择的完整因果句。",
    evidence: "有取舍依据的方向确认句；没有第二个真实候选时如实写“没有形成候选”。",
    only: "当前方向为什么能承担已确认的操作和预算，以及替代方向为何不够。",
    cannot: "状态变量、更新顺序、不变量和完整代码怎样落地。",
    nextQuestion: "怎样把题目对象变成状态，并保证更新顺序不会污染当前判断？",
    nextEvidence: "状态定义、一次转移、更新顺序、不变量和最小反例。",
    returnTo: "交接 7 的操作需求或交接 6 的预算；没有真实歧义就不要编造假候选。",
    blocked: "只有方法名、没有取舍依据、完整代码，或把熟悉程度当作正确性证明。",
  },
  {
    index: "09",
    stage: "阶段 7",
    stageTitle: "完整思维链",
    title: "把对象、状态、代码和反例接成一条链",
    question: "每个状态代表哪个题目对象，先更新谁，为什么不会漏、重复或误删？",
    whyNow: "方向已经确认，代码现在才有资格落地；任何变量和顺序都必须回到前面的人工过程。",
    paper: "逐段填写“题目对象 -> 人工动作 -> 操作需求 -> 状态变量 -> 伪代码 -> 代码位置 -> 更新顺序或不变量 -> 对应反例”，再闭卷重建。",
    evidence: "可验证的状态语义、初始状态、转移、更新顺序、不变量、代码映射和最小反例。",
    only: "当前方向怎样被完整实现，以及换一个边界时最早从哪里失效。",
    cannot: "另一条算法方向是否更好；这里不再换方向，只用反例修正实现。",
    nextQuestion: "换一个边界或闭卷重写时，哪一处会最先断？",
    nextEvidence: "最小反例、边界输入和一次不看资料的完整重建。",
    returnTo: "最先说不清的交接；状态或顺序错误回本段反例，方向没有依据回交接 8。",
    blocked: "更换算法方向、用模板顺序冒充证明，或用“运行通过”补缺失推导。",
  },
];

const BANK_STAGES = [
  {
    index: 1,
    label: "原题事实",
    handoff: "交接 1",
    evidence: "一份每条都能指回原句的输入、输出、保证、禁止和未知。",
    next: "继续到人话扩写",
  },
  {
    index: 2,
    label: "人话扩写",
    handoff: "交接 2",
    evidence: "关键原句先照抄，九项记录逐句有依据，最后合成一条别人能按时间演完的人话。",
    next: "继续到对象分析",
  },
  {
    index: 3,
    label: "对象、慢过程、第一次变化",
    handoff: "交接 3-5",
    evidence: "身份证据、逐行慢过程和第一次变化六项。",
    next: "继续读数据范围",
  },
  {
    index: 4,
    label: "数据范围与预算",
    handoff: "交接 6",
    evidence: "完整约束、最坏重复预算和被排除的复杂度家族。",
    next: "继续捕捉第二次变化",
  },
  {
    index: 5,
    label: "第二次变化",
    handoff: "交接 7",
    evidence: "四类现象的最小证据，以及未来需要的操作动词。",
    next: "继续比较候选",
  },
  {
    index: 6,
    label: "候选比较与方向确认",
    handoff: "交接 8",
    evidence: "有支持、缺口、失效条件和代价的方向确认句。",
    next: "继续到完整思维链",
  },
  {
    index: 7,
    label: "状态、顺序、不变量、代码和反例",
    handoff: "交接 9",
    evidence: "状态语义、更新顺序、不变量、代码映射和最小反例。",
    next: "回到题目列表",
  },
];

const EXPERIMENT_STATUS_LABELS = {
  main: "主方向",
  alternative: "合法替代",
  superseded: "正确但被预算淘汰",
  rejected: "门槛或反例淘汰",
};

const EXPERIMENT_DIMENSION_LABELS = {
  absorb: "易吸收",
  recall: "便于回忆",
  systems: "体系关联",
  chain: "大脑串联",
  debug: "编码定位",
  transfer: "迁移价值",
};

const EXPERIMENT_GATE_LABELS = {
  factGate: "事实保真",
  causalClosure: "因果闭包",
  codeTraceability: "代码可定位",
};

const EXPERIMENT_EVIDENCE_LABELS = {
  authorReview: "作者事后重建",
  userClosedBook: "本人闭卷",
  verifiedRuntime: "运行验证",
};

const EXPERIMENT_EVIDENCE_STATE_LABELS = {
  complete: "已完成",
  partial: "部分完成",
  "not-tested": "未测试",
  failed: "失败",
};

const TWO_SUM_NINE_HANDOFF_DEMO = [
  {
    title: "原题事实",
    text: "要交回两个不同的原始下标；两个值可以相同，但位置不能相同；题目保证只有一个答案，顺序不限；没有保证数组有序。",
    transition: "这些仍是静态事实，所以下一问只能是“一个人先固定谁、再检查谁”。",
  },
  {
    title: "人话扩写",
    text: "先把一个位置当作 i，再从它右边逐个检查 j；两个位置上的数相加等于 target 就交回 i、j，否则继续换 j。",
    transition: "过程能演，但值、位置和答案对还没有被证明是不同对象。",
  },
  {
    title: "对象",
    text: "用 [3,3]、target=6：两个 3 的值相同，位置 0 和位置 1 却是不同对象。答案属于位置，不属于数值本身。",
    transition: "身份分清了，但还没有逐行走过寻找答案的过程。",
  },
  {
    title: "最笨但正确的过程",
    text: "用 [3,2,4]、target=6：先查 (0,1)=5，再查 (0,2)=7，再查 (1,2)=6；每一对都使用不同位置。",
    transition: "过程得到答案了，但还不知道第一次合法对为什么能直接停止。",
  },
  {
    title: "第一次变化",
    text: "变化前没有合法位置对；触发事件是 (1,2) 第一次满足和等于 target；变化后得到合法答案；题目唯一性让此刻成为答案确定时刻。",
    transition: "答案时刻有了，但这份逐对检查在最大输入上是否太慢还不知道。",
  },
  {
    title: "数据范围",
    text: "n 最多 10^4，最坏约检查 n(n-1)/2 个位置对，约五千万次；数值可达正负 10^9，不能把数值直接当连续下标。这里只排除平方级全量重扫和按值域开表的家族。",
    transition: "预算露出重复，但还没有从同一过程中证明哪份历史会被再次读取。",
  },
  {
    title: "第二次变化",
    text: "用 [3,3] 重走：处理第二个 3 时，需要问“补数以前是否出现、在哪个位置”。这是重复查询；当前元素不能提前进入历史，这是顺序约束。",
    transition: "现在只知道需要按值查历史、取回原位置，并且查询要先于加入；还不知道哪个候选能承担。",
  },
  {
    title: "候选比较与方向确认",
    text: "排序会丢掉原下标；继续重扫会重复平方级工作。保存“历史值 -> 原下标”能按补数查询并取回位置。用 [3,3] 证明必须先查后加，否则会查到自己。",
    transition: "方向确认了，但状态如何初始化、代码如何更新、反例如何锁住顺序还没有落地。",
  },
  {
    title: "状态、更新顺序、不变量和代码",
    text: "处理 i 时，历史只保存下标小于 i 的值和位置。先查 target-nums[i]；找到就返回两个位置；找不到才加入 nums[i] -> i。不变量保证历史不会包含当前元素。",
    transition: "闭卷时从事实、手算、预算、操作和反例重新生成整条链，才算真正完成。",
  },
];

const BEGINNER_ACTION_STEPS = [
  {
    gap: "刚打开题，只有题面文字",
    action: "先遮住约束区、标签和题解；圈出返回要求，分开写“题目给我什么”和“要我交回什么”。",
    evidence: "输入、输出、边界和还不知道的部分。",
    blocked: "猜方法，或把示例当完整规则。",
  },
  {
    gap: "知道要求，但会直接把题干概括成“核心过程”",
    action: "关键原句先照抄，逐句写所指、执行者、第一步、重复动作、停止条件、交回内容、忽略后的错误和来源；全部写完后才合成过程。",
    evidence: "每条原句都有可核对记录，九项全部能指回原句，并合成一段普通人能照着执行的人话。",
    blocked: "先概括再补原句、只换同义词、把“理解题意”当动作，或提前优化。",
  },
  {
    gap: "能讲大概过程，但对象混在一起",
    action: "先写当前卡点，圈一句原句或把相同值写在两个位置上；新增证据成立后，再填七列对象表。",
    evidence: "值、位置、身份、有效期、关系和结果归属能够分开。",
    blocked: "没有身份证据就填对象表，或先列代码容器。",
  },
  {
    gap: "对象分清，但不知道最笨但正确的过程怎样走",
    action: "用一个最小但完整的例子，逐步写先看谁、处理谁、做什么、什么变了、为什么继续。",
    evidence: "一条能换例子复走的人工过程。",
    blocked: "用输入输出摘要代替演算。",
  },
  {
    gap: "过程走通，但说不清第一次变化和答案时机",
    action: "在过程记录里圈出第一次状态变化，写清谁发生变化、触发事件、变化前、变化后、答案确定时刻，以及为什么不是更早或更晚。",
    evidence: "第一次变化的六个字段，以及答案为什么恰好在这一刻确定。",
    blocked: "回答应该保存什么，或提前出现最终结构。",
  },
  {
    gap: "看见变化，但不知道是否值得处理",
    action: "现在才展开数据范围，在最坏输入上数核心动作重复量；范围只回答是否超预算和排除哪些量级，想到的方法另写成六项待验证方向。",
    evidence: "官方约束、操作预算、被排除的复杂度家族和未获证明资格的待验证方向。",
    blocked: "把待验证方向当结论，或在待验证区外直接写方法名。",
  },
  {
    gap: "知道贵，但不知道留下什么、何时丢掉",
    action: "带着预算回到同一过程，逐类检查重复查询、候选失效、子问题复用和顺序约束，再翻译成操作。",
    evidence: "四类现象的发生状态、最小证据和未来需要的操作。",
    blocked: "还没取证就报容器，或把候选池当成结论。",
  },
  {
    gap: "操作需求具体，但不知道哪个候选能承担",
    action: "把候选的支持、缺口、失效条件和代价逐项比较，写完整因果句。",
    evidence: "有取舍依据的方向确认句；没有真实候选时如实记录。",
    blocked: "只报方法名、编造假候选，或把熟悉程度当证明。",
  },
  {
    gap: "方向已经确认，但状态和代码接不上过程",
    action: "把对象、人工动作、状态、伪代码、Java 代码位置和反例逐段接起来。",
    evidence: "推导链、更新顺序和对应反例。",
    blocked: "让运行通过反过来补缺失的推导。",
  },
];

const HUMAN_ACCEPTANCE_RULES = [
  {
    index: "01",
    title: "题目事实错误一票否决",
    text: "原句、输入输出或约束读错时，后续过程、预算和方向全部失效，不能靠更长的解释补偿。",
  },
  {
    index: "02",
    title: "流畅解释、知道方法名和代码跑通都不等于理解",
    text: "它们只说明表达、记忆或运行结果，不能替代对象过程、操作预算、候选比较和代码映射。",
  },
  {
    index: "03",
    title: "闭卷后必须重新生成判断",
    text: "要重建题目事实、人工过程和方向确认；只复述最终答案或默写代码，不算通过。",
  },
];

const KEYWORD_TRIGGERS = [
  {
    keyword: "下标、位置、第几天",
    gap: "答案跟着值本身，还是跟着原位置",
    action: "把两个相同的值写在两个不同位置，分别标出身份和结果归属",
    evidence: "相同值仍是两个对象，答案绑定到正确位置",
    still: "还不知道一个普通人按什么顺序执行",
  },
  {
    keyword: "之后、第一个、最近",
    gap: "比较方向、起点和停止时刻是什么",
    action: "画出从当前对象出发的方向，并圈出第一次满足条件的位置",
    evidence: "方向固定，停止时刻绑定在第一次事件上",
    still: "还不知道哪个对象会在这一刻发生变化",
  },
  {
    keyword: "严格更高、最多、恰好",
    gap: "相等算不算，候选出现是否等于答案确定",
    action: "在最小例子上分别检查相等和真正满足条件的情况",
    evidence: "比较边界和答案确定时刻有了具体例子",
    still: "还不知道这份过程要重复多少轮",
  },
  {
    keyword: "同一个元素只能用一次、可以重复使用",
    gap: "对象何时失效，何时还能再次被选中",
    action: "写出一次选择前后的状态，并检查当前对象是否可能被提前算进历史",
    evidence: "对象有效期和读取、加入的先后关系",
    still: "还不知道哪份状态会被后续事件重复读取",
  },
  {
    keyword: "唯一答案、找不到返回",
    gap: "题目给了什么停止保证，无解时交回什么",
    action: "把停止条件和无解返回分别写成可检查的纸面规则",
    evidence: "第一次合法结果是否已经足够，以及无解路径",
    still: "还不知道更贵的慢过程是否超出预算",
  },
  {
    keyword: "有序、连续区间",
    gap: "顺序或连续性是否真的参与当前人工动作",
    action: "回到慢过程，指出这条性质改变了哪一次比较或哪一段范围",
    evidence: "当前过程是否真的依赖顺序，失去它会发生什么",
    still: "还不知道未来需要查询、删除或保序哪些信息",
  },
  {
    keyword: "1 <= n <= ...",
    gap: "逐轮重复的慢过程在最坏输入上是否超预算",
    action: "取最坏输入形状，数一轮核心动作，再乘最坏轮数",
    evidence: "操作预算和被排除的复杂度家族",
    still: "范围不能直接宣布算法，仍需第二次变化和候选比较",
  },
];

const ACCEPTANCE_STATES = [
  {
    index: "01",
    title: "通过",
    text: "交接六项与自然可达七项全部成立：只完成当前任务，纸面产物可见，结论边界清楚，下一问由证据自然产生，没有越级词。",
  },
  {
    index: "02",
    title: "证据不足",
    text: "动作做了，但产物回答不了当前疑问。留在本交接补证据；仍不足就退回最早缺失处。",
  },
  {
    index: "03",
    title: "越级",
    text: "当前交接出现了后面阶段才允许的方法名、结构、变化或代码。删除结论，回到最早越级处重走。",
  },
  {
    index: "04",
    title: "事实错误",
    text: "原句、输入输出、保证或禁止读错。一票否决，回到交接 1；后面的过程、预算和方向全部作废。",
  },
];

const NATURAL_REACHABILITY_CHECKS = [
  {
    index: "01",
    title: "上一份证据真的存在吗？",
    text: "遮住当前交接后面的全部内容，只留上一份产物。指不出具体原句、对象、手算、变化、预算或操作记录，就退回上一交接补证据。",
  },
  {
    index: "02",
    title: "当前疑问确实由这份证据的缺口逼出吗？",
    text: "当前问题必须正好追问上一份证据仍不能说明的那一处，而不是从标题、模板或最终方法倒着补一个问法。",
  },
  {
    index: "03",
    title: "删掉上一份证据，这一问会消失吗？",
    text: "暂时删掉上一份原句、对象、手算、变化、预算或操作证据。当前问题如果仍原样存在，它来自模板或答案，不来自现场。",
  },
  {
    index: "04",
    title: "回答当前问题只用了当时可见的信息吗？",
    text: "回答时只能使用当时已经出现的原句、例子、手算、预算或操作需求；后文的方法名、代码和结论不能倒灌成现场依据。",
  },
  {
    index: "05",
    title: "方法名最早出现在哪里？",
    text: "交接 1 到 5 不出现选择语气；交接 6 只进入待验证区；交接 8 才能选择和否决候选；交接 9 才映射代码。",
  },
  {
    index: "06",
    title: "新增证据的边界说清了吗？",
    text: "分别写清这份证据只能证明什么、仍不能证明什么。一个例子不能自动证明全部输入，预算也不能自动证明方向。",
  },
  {
    index: "07",
    title: "换掉一个最小条件，最早从哪里失效？",
    text: "只改一个会改变答案位置、停止时刻、对象寿命或重复结构的条件，指出整条链最早要退回哪次交接。",
  },
];

const NATURAL_CONDITION_SWAPS = [
  {
    original: "两数之和要求返回原下标",
    changed: "改成只返回两个值",
    failure: "交接 3：值、位置和结果归属改变",
    reason: "排序候选不再因“必须保留原下标”失效，交接 8 的取舍必须重写。",
  },
  {
    original: "每日温度要求第一次“严格更高”",
    changed: "改成“高于或等于”",
    failure: "交接 2：动作改变和停止条件改变",
    reason: "第一次变化、结算时机和交接 8 的条件都要跟着改。",
  },
  {
    original: "零钱兑换允许每种硬币无限次使用",
    changed: "改成每种只能用一次",
    failure: "交接 2：一次选择的后果改变",
    reason: "慢过程、子问题是否可复用以及状态含义都要重新取证。",
  },
];

const BEGINNER_QUESTION_CARD = [
  {
    index: "01",
    stage: "阶段 1 · 刚读完题",
    ask: "我刚读完题，题目到底给了我什么，要我交回什么？",
    gap: "我刚读完，只能抓住一些名词；题目事实、未知和脑中的方法名还没有分开，所以现在只能先问这一句。",
    evidence: "输入、输出、示例、保证、禁止和未知能分开，且每条都有原题来源。",
    unlock: "答完只得到有来源的题目事实；仍然不能选择算法。",
    blocked: "算法名、结构名、复杂度结论、题目没有保证的条件。",
  },
  {
    index: "02",
    stage: "阶段 2 · 能复述，但不会动手",
    ask: "我先照抄哪一句原题；它里面的代词、方向和时间点分别指谁？",
    gap: "我能复述事实，却可能直接把原句概括成“核心过程”；一旦原句被改写，后面的动作就找不到依据，所以现在必须先逐句扩写。",
    evidence: "关键原句先照抄；所指、执行者、第一步、重复动作、停止条件、交回内容、具体防错和来源都能逐项核对；全部记录合成后别人能按时间演完。",
    unlock: "答完得到有原句来源的可执行过程；仍然没有优化依据。",
    blocked: "先概括再补原句、优化理由、最终方法名、没有来源的规则。",
  },
  {
    index: "03",
    stage: "阶段 3 · 先分清对象",
    ask: "两个看起来一样的值，算同一个对象，还是两个不同位置上的对象？",
    gap: "我能讲一个大概过程，却还分不清值、位置、身份和关系。此刻只能先写具体卡点，再做一个纸面动作并记录新增证据；证据出现后才填对象表，不能先选代码容器。",
    evidence: "实际纸面动作产生身份证据；元素、位置、身份、关系、目标和结果能分开，相同的值不会误当成同一个对象。",
    unlock: "答完得到有证据支持的题目对象和关系；此时还没有走人工过程，也还不知道答案何时确定。",
    blocked: "没有新增证据就列对象；代码容器、结构选择、优化结论、尚未手算就宣布的变化。",
  },
  {
    index: "04",
    stage: "阶段 3 · 再走最笨但正确的过程",
    ask: "照着最笨的办法，先看谁、接着看谁，什么时候停？",
    gap: "对象已经分清，但还没有一条能在最小完整例子上按时间走到答案的人工过程；所以现在只走最笨的过程，不解释优化理由。",
    evidence: "换一个最小完整例子仍能照着复走，且每一步都能指出处理了哪个对象。",
    unlock: "答完只得到人工过程；仍然不知道第一次变化和答案确定时刻。",
    blocked: "优化结论、最终结构，或用输入输出摘要替代完整演算。",
  },
  {
    index: "05",
    stage: "阶段 3 · 捕捉第一次变化",
    ask: "哪一刻哪个对象从什么状态变成什么状态，答案为什么从这一刻开始确定？",
    gap: "人工过程已经走完，第一次停止、写入或候选成立的动作现在才真实可见；此前无法回答答案何时确定。",
    evidence: "变化前、触发事件、变化后和答案确定时刻，且答案时刻能指回原题保证。",
    unlock: "答完只得到第一次变化和答案时机；仍然不能回答应该保存什么。",
    blocked: "保存方案、最终结构、优化结论，或把第一次算出候选直接当成答案。",
  },
  {
    index: "06",
    stage: "阶段 4 · 第一次变化之后才读数据范围",
    ask: "慢过程最坏重复多少，哪些复杂度家族承受不了？范围后的方法记忆有没有写成六项待验证方向？",
    gap: "第一次变化已经说清，但还没有操作预算；方法记忆可能同时出现，所以现在只计算代价，并把记忆降级为待验证方向。",
    evidence: "官方约束、操作预算和排除家族分开；待验证方向写全方向、想消除的重复、依赖条件、预算、缺失证据和不能选的理由六项。",
    unlock: "答完只得到预算、排除家族和未获证明资格的待验证方向；交接 8 前不能成为结论。",
    blocked: "把待验证方向当结论、在待验证区外直接写方法名，或从范围直接点名算法。",
  },
  {
    index: "07",
    stage: "阶段 5 · 带着预算回到同一过程",
    ask: "哪份信息会重复读取，哪批候选会失效，哪个子问题会复用，哪条顺序不能乱？",
    gap: "预算已经说明慢过程可能太贵，但还没有回到过程里证明哪份工作真的重复、失效、复用或必须保序。",
    evidence: "四类现象逐项标记发生或未发生，并有最小例子；真实现象已翻译成查询、加入、删除、取极值或保序操作。",
    unlock: "答完才形成操作需求；仍然不能报容器或完整伪代码。",
    blocked: "具体容器、完整伪代码，或没有最小证据就宣布优化。",
  },
  {
    index: "08",
    stage: "阶段 6 · 操作需求已经具体",
    ask: "哪个候选真能承担这些操作，另一个候选在哪个条件下失效？",
    gap: "操作需求已经具体，但候选还没有和操作、寿命、预算及失效条件逐项比较，所以现在才轮到具体方向。",
    evidence: "完整方向确认句；真实候选都有支持、缺口、失效条件和代价；没有真实歧义时不制造假候选。",
    unlock: "答完才允许进入状态、更新顺序和代码推导。",
    blocked: "只有方法名、没有取舍证据、直接写完整 Java。",
  },
  {
    index: "09",
    stage: "阶段 7 · 方向已经确认",
    ask: "对象怎样变成状态，先更新谁，为什么不会漏、重复或误删？",
    gap: "方向和操作需求已经确认，但变量、更新顺序和代码还没有逐段接上过程，所以现在才进入完整推导链。",
    evidence: "状态、转移、更新顺序、不变量、代码和反例都能回到题目对象、第一次变化与第二次变化。",
    unlock: "答完可以闭卷重建判断路径、伪代码、Java 和测试。",
    blocked: "新的算法方向、未经验证的模板顺序、用运行通过代替证明。",
  },
];

const READING_HARD_GATES = [
  {
    index: "01",
    title: "范围先算预算，再降级方法记忆",
    text: "先数慢过程重复了多少次核心动作，再排除不能稳定承受的复杂度家族。脑中的方法记忆只能写进明确标记的待验证方向，并补齐六项证据；它仍未获证明资格，范围不能替人宣布算法。",
  },
  {
    index: "02",
    title: "第二次变化后才确认方向",
    text: "第一次变化只说发生了什么；必须再用最小例子证明重复、失效或复用真实存在，之后才允许写完整方向确认句。",
  },
  {
    index: "03",
    title: "没有来源不能进入下一步",
    text: "关键结论只能来自原句事实、手算推导、操作预算、候选假设或设计选择。来源混用时要拆开重写。",
  },
];

const LIVE_GENERATION_RULES = [
  {
    index: "01",
    title: "现场类型",
    text: "先标明这是现场推导、事后重建还是事后校验。已经知道答案再重走理解链，不能把自己写成第一次独立发现。",
  },
  {
    index: "02",
    title: "上一份证据",
    text: "写下上一交接真正留下的纸面产物。第一份证据固定为题面、示例和返回要求已经分开，后续必须逐字继承上一交接的新增证据。",
  },
  {
    index: "03",
    title: "它已经能回答 / 仍然不能回答",
    text: "分别写出这份证据直接支持的有限结论，以及它留下的最早缺口。不能把“已经看见一个例子”改写成“已经证明所有输入”。",
  },
  {
    index: "04",
    title: "本步疑问",
    text: "这一问必须由上一份证据的缺口逼出。删掉上一份证据后，如果这一问仍然原样存在，它来自标题、模板或答案。",
  },
  {
    index: "05",
    title: "纸上动作",
    text: "动作必须是现在就能执行的圈、写、走、数或比较。只写“想一下”“分析关系”不产生下一份可以继承的证据。",
  },
  {
    index: "06",
    title: "新增证据",
    text: "动作完成后，纸上必须多出一份能核对的新产物。没有新增证据，就不算跨过当前交接，也不能继续问下一问。",
  },
  {
    index: "07",
    title: "新增证据的边界",
    text: "再次写清这份新证据仍不能回答什么。一个最小例子不能自动承担全部输入，预算也不能自动指定实现方向。",
  },
  {
    index: "08",
    title: "证据不足退回",
    text: "指回最早缺失证据的交接。后面的方法名、结构或代码不能反向替前面补证。",
  },
  {
    index: "09",
    title: "一次只跨一步",
    text: "当前卡只处理一个缺口。整题完成后再保存九字段诊断留痕，检查九个交接能否逐份继承，而不是边做边填完整诊断表。",
  },
];

const READING_SOURCE_RULES = [
  ["原句事实", "题目写了什么", "不能证明算法方向"],
  ["手算推导", "这个例子发生了什么", "不能证明所有输入"],
  ["操作预算", "最多重复多少", "不能指定具体方法"],
  ["候选假设", "方向可能承担什么", "不能当成已选中"],
  ["设计选择", "状态和代码怎样落实", "不能反证方向正确"],
];

const ALGORITHM_CHAIN_STEPS = [
  {
    index: "01",
    title: "定义状态的真实含义",
    question: "每个变量保存的是哪一个题目事实？它是否足够支持下一步判断？",
    novice: "小白常以为变量名就是状态定义。真正的问题是：这个变量在题目世界里覆盖哪些对象，未来哪一步会读取它。",
    must: [
      "用完整句子定义状态，例如“下标 i 之前出现过的数值及其位置”。",
      "区分状态、临时变量、输入本身和最终答案。",
      "说明状态为什么足够，以及哪些更细的信息可以被压缩掉。",
    ],
    frame: "变量……表示……；它覆盖的对象范围是……；我不保存……，因为后续判断只需要……。",
    reject: "只写 dp[i]、left、right 等名字，却不能在题目世界里说清它们代表什么。",
  },
  {
    index: "02",
    title: "确定初始状态、停止条件和答案时机",
    question: "过程从哪里开始，什么时候结束，结果在哪一步被产生或读取？",
    novice: "小白常靠模板决定初值。回到最小例子的起点，看每个初值在现实中代表什么，初始化才有来源。",
    must: [
      "逐项写出初始值，并说明它对应的现实含义。",
      "说明循环或递归的停止条件，以及停止时哪些状态已经完整。",
      "指出答案是在过程中立即产生，还是最后从状态中读取。",
    ],
    frame: "在还没有处理任何对象前，……；当……时过程停止；答案在……时产生，因为从那时起……已经确定。",
    reject: "初始化靠模板记忆，停止条件与题目目标脱节，或说不出为什么最后返回这个变量。",
  },
  {
    index: "03",
    title: "写清一次状态转移",
    question: "当前事件到来后，先读什么、计算什么、写入什么？下一轮凭什么还能继续？",
    novice: "小白常能写出循环，却不知道一次循环改变了什么。把一轮拆成读取、计算和写入，才能预测下一轮。",
    must: [
      "把一次转移拆成输入事件、旧状态、计算、新状态四部分。",
      "在最小例子上逐轮演算至少三轮，并预测下一轮。",
      "解释当前选择依赖的题目条件，不把转移写成只有代码才能读懂的形式。",
    ],
    frame: "第……轮读取……；根据……计算……；然后把……更新为……；下一轮因此可以继续做……。",
    reject: "能写出循环，却不能手算下一轮；或状态更新只能用运行结果反推。",
  },
  {
    index: "04",
    title: "确认更新顺序",
    question: "查询、计算、写入、删除和覆盖中，哪两个动作交换后会产生错误？",
    novice: "小白常背“先查后写”，却说不清交换后的错误。用一个最小输入让错误真的发生，顺序理由才成立。",
    must: [
      "指出同一轮里多个写操作的依赖顺序。",
      "说明“先查后写”“先取后删”“先保存旧值再覆盖”等原因。",
      "构造一个最小输入，展示错误顺序实际会错在哪里。",
    ],
    frame: "必须先……再……，因为如果反过来，……会读取到本轮刚写入的……，导致……。",
    reject: "只会背代码顺序，不能指出交换顺序后产生的具体错误结果。",
  },
  {
    index: "05",
    title: "建立不变量与正确性理由",
    question: "每一步开始和结束时，什么关系始终成立？它如何保证不漏解、不重复、不误删？",
    novice: "小白常把正确性说成“模板保证”。不变量要分别回答为什么不会漏、不会重复，以及为什么可以安全丢弃。",
    must: [
      "写出与当前算法对象绑定的一条或几条不变量。",
      "说明每条不变量依赖哪些题目条件和更新顺序。",
      "把“不会漏”和“不会多”分别说清，而不是只给一个总体结论。",
    ],
    frame: "每一轮开始时始终有……；因此已经处理的范围内……不会漏；每次只在……时结算，因此不会……。",
    reject: "用“显然”“标准做法”或“模板保证”代替证明，或只复述复杂度。",
  },
  {
    index: "06",
    title: "从所需操作反推结构",
    question: "算法过程实际需要哪些查询和修改？所选结构的长处是否正好对应这些操作？",
    novice: "小白常先选结构再找用途。反过来，从过程真正需要的查询、插入、删除和取极值，比较哪个结构最贴合。",
    must: [
      "列出过程中必须支持的查询、插入、删除、取极值、遍历或回退。",
      "比较数组、哈希、栈、队列、堆、树或图结构的具体操作代价。",
      "说明更简单的结构为什么不够，以及当前结构的额外空间换来了什么。",
    ],
    frame: "过程必须频繁……；数组在这里需要……，而……可以在……时间内完成……；因此结构选择服务于……，不是为了套标签。",
    reject: "先写结构名再倒推理由，或无法说出同一操作在替代结构中的代价。",
  },
  {
    index: "07",
    title: "伪代码、Java 与过程逐段对齐",
    question: "每一段代码对应自然语言中的哪个对象和动作？关键标识符与更新位置能否一一指回？",
    novice: "小白常让代码跑通就算理解。逐段对齐是在确认每一行是否真的对应一个题目对象、动作或状态变化。",
    must: [
      "先写与状态定义一致的伪代码，再写清晰 Java 基准实现。",
      "先填“题目对象 -> 人工动作 -> 第二次变化提出的操作要求 -> 状态变量 -> 伪代码 -> Java 代码位置 -> 更新顺序或不变量 -> 对应反例”。",
      "逐个解释初始化、循环、判断、读取、写入和返回；任何一行接不上都回到最早缺口。",
      "保留能说明过程的中间变量，不以短代码替代尚未展开的推理。",
    ],
    frame: "题目对象……在人工过程里……；它要求……操作；因此状态变量是……；伪代码步骤……对应 Java 代码位置……；它必须位于……之后，因为……；如果反过来，反例……会出错。",
    reject: "代码能运行，但换一个变量名或改变一行位置后，无法解释行为为什么变化。",
  },
  {
    index: "08",
    title: "反例、边界与闭卷重建",
    question: "改哪个条件会让模型失效？关闭资料后，能否独立重建过程、代码和自己的检查输入？",
    novice: "小白常把闭卷重建变成默写代码。真正要重建的是读题、方向、模型、代码和自测之间的连续关系。",
    must: [
      "主动构造一个挑战不变量的最小输入并完整演算。",
      "把空输入、单元素、重复值、极端值等边界落到具体状态变化上。",
      "闭卷完成口述、手算、伪代码、Java 和自测，只记录最早真实缺口。",
    ],
    frame: "当条件……改变后，模型会在……失效，最小反例是……；我在闭卷时第一处卡住的是……，下一次从这里继续。",
    reject: "边看答案边抄、只列边界名称，或用“运行通过”和“看懂了”代替独立重建。",
  },
];

marked.setOptions({
  gfm: true,
  breaks: false,
  mangle: false,
});

document.addEventListener("DOMContentLoaded", start);
window.addEventListener("hashchange", route);
window.addEventListener("scroll", updateTocOnScroll, { passive: true });
window.addEventListener("resize", closeSidebarOnDesktop);
window.addEventListener("keydown", handleGlobalKeydown);

async function start() {
  setTheme(readTheme());
  bindShellEvents();
  refreshIcons();

  try {
    const response = await fetch("assets/manifest.json", { cache: "no-cache" });
    if (!response.ok) {
      throw new Error(`内容清单读取失败：HTTP ${response.status}`);
    }
    state.manifest = await response.json();
    state.linkIndex = buildDocumentIndex(state.manifest.docs);
    state.flatDocs = flattenNavigation(state.manifest.nav).map((item) => item.path);
    elements.revisionLabel.textContent = `${state.manifest.stats.problems} 道题 · ${state.manifest.stats.reviews} 篇复习`;
    elements.buildLabel.textContent = `版本 ${state.manifest.revision} · 自动发布`;
    renderSidebar();
    route();
  } catch (error) {
    renderFatalError(error);
  }
}

function bindShellEvents() {
  elements.sidebarToggle.addEventListener("click", () => toggleSidebar(true));
  elements.sidebarClose.addEventListener("click", () => toggleSidebar(false));
  elements.sidebarScrim.addEventListener("click", () => toggleSidebar(false));
  elements.sidebarNav.addEventListener("click", handleSidebarClick);
  elements.searchTrigger.addEventListener("click", openSearch);
  elements.searchBackdrop.addEventListener("click", closeSearch);
  elements.searchClose.addEventListener("click", closeSearch);
  elements.searchInput.addEventListener("input", handleSearchInput);
  elements.themeToggle.addEventListener("click", toggleTheme);
  elements.content.addEventListener("click", handleContentClick);
  elements.content.addEventListener("input", handleContentControls);
  elements.content.addEventListener("change", handleContentControls);
}

function route() {
  const target = parseRoute();
  document.body.classList.remove("bank-stage-focus");
  toggleSidebar(false);
  closeSearch();
  if (target.home) {
    renderHome();
    return;
  }
  if (target.review) {
    renderReviewCenter(target.query);
    return;
  }
  if (target.bank) {
    renderFactBank(target.query);
    return;
  }
  loadDocument(target.path, target.anchor);
}

function parseRoute() {
  const raw = window.location.hash.replace(/^#\/?/, "");
  if (!raw) {
    return { home: true };
  }
  const [encodedPath, query = ""] = raw.split("?");
  if (encodedPath === "review") {
    return { review: true, query: new URLSearchParams(query) };
  }
  if (encodedPath === "bank") {
    return { bank: true, query: new URLSearchParams(query) };
  }
  if (!encodedPath.startsWith("doc/")) {
    return { home: true };
  }
  const path = encodedPath
    .slice(4)
    .split("/")
    .map((part) => decodeURIComponent(part))
    .join("/");
  const anchor = new URLSearchParams(query).get("id");
  return { home: false, path, anchor };
}

function docHref(path, anchor = "") {
  const encoded = path.split("/").map((part) => encodeURIComponent(part)).join("/");
  const suffix = anchor ? `?id=${encodeURIComponent(anchor)}` : "";
  return `#/doc/${encoded}${suffix}`;
}

function flattenNavigation(nav) {
  const items = [];
  for (const section of nav) {
    if (section.items) {
      items.push(...section.items);
    }
    if (section.topics) {
      for (const topic of section.topics) {
        items.push(...topic.items);
      }
    }
  }
  return items;
}

function renderSidebar() {
  const currentDoc = state.manifest.docs[state.currentPath];
  elements.sidebarNav.innerHTML = `
    <div class="landmark-links">
      <a class="review-nav-link fact-bank-nav-link ${state.bankActive ? "active" : ""}" href="#/bank">
        <span class="review-nav-icon"><i data-lucide="library-big"></i></span>
        <span>
          <strong>算法题库与推导</strong>
          <small>官方题面 · 分层推导 · 五类视图</small>
        </span>
        <i data-lucide="arrow-up-right"></i>
      </a>
      <a class="review-nav-link ${state.reviewActive ? "active" : ""}" href="#/review">
        <span class="review-nav-icon"><i data-lucide="rotate-ccw"></i></span>
        <span>
          <strong>复习中心</strong>
          <small>人类读题 · 方向确认 · 推导链</small>
        </span>
        <i data-lucide="arrow-up-right"></i>
      </a>
    </div>
    <div class="sidebar-stage-hold" role="note">
      <strong>当前停在事实与过程阶段</strong>
      <span>知识导航到方向确认后再展开，避免题型名称提前替代你的判断。</span>
    </div>
    ${state.manifest.nav
      .map((section) => renderNavSection(section, currentDoc))
      .join("")}
  `;
  refreshIcons();
  updateActiveNav();
}

function renderNavSection(section, currentDoc) {
  const isActiveSection = currentDoc?.category === section.id;
  const isOpen = isActiveSection || section.id === "start";
  const body = section.topics
    ? section.topics.map((topic) => renderNavTopic(topic, currentDoc, section.id)).join("")
    : `<ul class="nav-list">${(section.items || []).map((item) => renderNavItem(item)).join("")}</ul>`;
  const sectionIcon = navSectionIcon(section.id);

  return `
    <section class="nav-section ${isOpen ? "is-open" : ""} ${isActiveSection ? "is-active" : ""}" data-section="${escapeAttribute(section.id)}">
      <button class="nav-section-toggle" type="button" aria-expanded="${String(isOpen)}">
        <i data-lucide="${sectionIcon}"></i>
        <span>${escapeHtml(section.label)}</span>
        <i class="chevron" data-lucide="chevron-right"></i>
      </button>
      <div class="nav-section-body">${body}</div>
    </section>
  `;
}

function renderNavTopic(topic, currentDoc, sectionId) {
  const topicCategory = topic.category || sectionId;
  const isOpen = currentDoc?.category === topicCategory && currentDoc.topic === topic.label;
  return `
    <section class="nav-topic ${isOpen ? "is-open" : ""}" data-topic="${escapeAttribute(topic.label)}">
      <button class="nav-topic-toggle" type="button" aria-expanded="${String(isOpen)}">
        <i class="chevron" data-lucide="chevron-right"></i>
        <span>${escapeHtml(topic.label)}</span>
        <b class="nav-count">${topic.items.length}</b>
      </button>
      <div class="nav-topic-body">
        <ul class="nav-list">${topic.items.map((item) => renderNavItem(item)).join("")}</ul>
      </div>
    </section>
  `;
}

function renderNavItem(item) {
  const number = item.category === "problems"
    ? (item.path.match(/(\d+)/)?.[1] || "")
    : item.category === "review"
      ? (item.path.split("/").pop()?.match(/^(\d+)/)?.[1] || "·")
    : item.category.slice(0, 1).toUpperCase();
  const shortTitle = item.category === "problems" ? cleanProblemTitle(item.title) : item.title;
  return `
    <li>
      <a class="nav-link" href="${docHref(item.path)}" data-path="${escapeAttribute(item.path)}" title="${escapeAttribute(item.title)}">
        <span class="nav-number">${escapeHtml(number)}</span>
        <span class="nav-title">${escapeHtml(shortTitle)}</span>
      </a>
    </li>
  `;
}

function cleanProblemTitle(title) {
  return title
    .replace(/^\d+\.\s*/, "")
    .split("/")[0]
    .trim();
}

function navSectionIcon(id) {
  return {
    start: "play",
    problems: "list-checks",
    core: "boxes",
    models: "network",
    concepts: "git-branch",
    comparisons: "columns-3",
    java: "coffee",
    resources: "library",
    review: "repeat-2",
  }[id] || "folder";
}

function handleSidebarClick(event) {
  const sectionToggle = event.target.closest(".nav-section-toggle");
  if (sectionToggle) {
    const section = sectionToggle.closest(".nav-section");
    section.classList.toggle("is-open");
    sectionToggle.setAttribute("aria-expanded", String(section.classList.contains("is-open")));
    return;
  }
  const topicToggle = event.target.closest(".nav-topic-toggle");
  if (topicToggle) {
    const topic = topicToggle.closest(".nav-topic");
    topic.classList.toggle("is-open");
    topicToggle.setAttribute("aria-expanded", String(topic.classList.contains("is-open")));
    return;
  }
  if (event.target.closest(".nav-link")) {
    toggleSidebar(false);
  }
}

function updateActiveNav(path = state.currentPath) {
  elements.sidebarNav
    .querySelectorAll(".nav-link.active, .review-nav-link.active")
    .forEach((link) => link.classList.remove("active"));
  if (state.bankActive) {
    elements.sidebarNav.querySelector(".fact-bank-nav-link")?.classList.add("active");
    return;
  }
  if (state.reviewActive) {
    elements.sidebarNav.querySelector(".review-nav-link")?.classList.add("active");
    return;
  }
  if (!path) {
    return;
  }
  const active = elements.sidebarNav.querySelector(`.nav-link[data-path="${cssEscape(path)}"]`);
  if (!active) {
    return;
  }
  active.classList.add("active");
  active.closest(".nav-section")?.classList.add("is-open");
  active.closest(".nav-topic")?.classList.add("is-open");
  requestAnimationFrame(() => active.scrollIntoView({ block: "nearest" }));
}

async function loadDocument(path, anchor = null) {
  const doc = state.manifest.docs[path];
  if (!doc) {
    renderNotFound(path);
    return;
  }
  state.reviewActive = false;
  state.bankActive = false;
  state.currentPath = path;
  state.currentAnchor = anchor;
  updateActiveNav(path);
  rememberDocument(path);
  elements.tocNav.innerHTML = "";
  elements.content.innerHTML = loadingMarkup("正在打开文档...");

  try {
    const response = await fetch(`content/${encodePath(path)}`, { cache: "no-cache" });
    if (!response.ok) {
      throw new Error(`文档读取失败：HTTP ${response.status}`);
    }
    const markdown = stripFrontmatter(await response.text());
    const prepared = transformWikiLinks(markdown, path);
    const rendered = marked.parse(prepared);
    const safeHtml = DOMPurify.sanitize(rendered, {
      ADD_ATTR: ["data-doc", "target", "rel"],
    });
    elements.content.innerHTML = renderDocumentShell(doc, safeHtml);
    prepareArticle(path, doc);
    renderPager(path);
    document.title = `${doc.title} · ${state.manifest.title}`;
    refreshIcons();
    requestAnimationFrame(() => scrollToRequestedAnchor(anchor));
  } catch (error) {
    renderDocumentError(error, path);
  }
}

function renderDocumentShell(doc, safeHtml) {
  const meta = renderMeta(doc);
  const summary = doc.excerpt ? `<p class="page-summary">${escapeHtml(doc.excerpt)}</p>` : "";
  const isReview = doc.category === "review";
  const indexTarget = isReview ? "LeetCode-系统复习/00-总入口.md" : "README.md";
  const indexLabel = isReview ? "复习总入口" : "总索引";
  const reviewStrip = doc.type === "problem" ? renderProblemReviewStrip(doc) : "";
  return `
    <header class="page-head">
      <nav class="breadcrumbs" aria-label="面包屑">
        <a href="#/">学习首页</a>
        <i data-lucide="chevron-right"></i>
        <a href="${docHref(indexTarget)}">${indexLabel}</a>
        <i data-lucide="chevron-right"></i>
        <span>${escapeHtml(doc.categoryLabel)}</span>
        ${doc.topic && doc.topic !== "总览" ? `<i data-lucide="chevron-right"></i><span>${escapeHtml(doc.topic)}</span>` : ""}
      </nav>
      <h1 class="page-title">${escapeHtml(doc.title)}</h1>
      ${summary}
      ${meta}
      ${reviewStrip}
    </header>
    <div class="markdown-body">${safeHtml}</div>
  `;
}

function renderProblemReviewStrip(doc) {
  const status = doc.reviewStatus || "未安排";
  const nextReview = doc.nextReview || "未排期";
  const attempts = Number.isInteger(doc.independentAttempts) ? doc.independentAttempts : 0;
  const errors = Array.isArray(doc.errorTags) ? doc.errorTags : [];
  const reviewHref = `#/review?query=${encodeURIComponent(cleanProblemTitle(doc.title))}`;
  return `
    <section class="problem-review-strip" aria-label="本题闭卷复习入口">
      <div class="problem-review-callout">
        <span><i data-lucide="git-branch"></i>完整链检查</span>
        <strong>先从代码解释倒推过程，再闭卷重建。</strong>
        <small>复习状态和日期只用于安排回访，不代表已经掌握。</small>
      </div>
      <div class="problem-review-actions">
        <a class="primary-button compact" href="${reviewHref}">
          <i data-lucide="book-open-check"></i>闭卷重建本题
        </a>
        <a class="secondary-button compact" href="${docHref("学习看板/单题复习工作台.md")}">
          <i data-lucide="list-checks"></i>记录断点
        </a>
      </div>
      <div class="problem-review-facts" aria-label="本题复习属性">
        <span><i class="review-status-dot review-status-${reviewStatusClass(status)}"></i>${escapeHtml(status)}</span>
        <span>${escapeHtml(doc.mastery || "未学")}</span>
        <span>${nextReview === "未排期" ? "未排期" : `下次 ${escapeHtml(nextReview)}`}</span>
        <span>独立 ${attempts} 次</span>
        <span class="problem-review-errors">${errors.length ? errors.map((tag) => escapeHtml(tag)).join("、") : "暂无错因"}</span>
      </div>
    </section>
  `;
}

function renderMeta(doc) {
  const chips = [];
  chips.push(`<span class="meta-chip"><i data-lucide="folder-tree"></i>${escapeHtml(doc.categoryLabel)}</span>`);
  if (doc.topic) {
    chips.push(`<span class="meta-chip"><i data-lucide="tag"></i>${escapeHtml(doc.topic)}</span>`);
  }
  if (doc.mastery) {
    chips.push(`<span class="meta-chip mastery-${escapeAttribute(doc.mastery)}"><i data-lucide="target"></i>${escapeHtml(doc.mastery)}</span>`);
  }
  if (doc.reviewStatus) {
    chips.push(`<span class="meta-chip review-${escapeAttribute(doc.reviewStatus)}"><i data-lucide="calendar-clock"></i>${escapeHtml(doc.reviewStatus)}</span>`);
  }
  return `<div class="meta-row">${chips.join("")}</div>`;
}

function prepareArticle(path, doc) {
  const markdownBody = elements.content.querySelector(".markdown-body");
  if (!markdownBody) {
    return;
  }

  const firstHeading = markdownBody.querySelector("h1");
  if (firstHeading && normalizeText(firstHeading.textContent) === normalizeText(doc.title)) {
    firstHeading.remove();
  }

  const usedIds = new Set();
  const headings = [];
  markdownBody.querySelectorAll("h1, h2, h3, h4").forEach((heading) => {
    const text = heading.textContent.trim();
    if (!text) {
      return;
    }
    let id = slugify(text) || "section";
    let suffix = 2;
    while (usedIds.has(id)) {
      id = `${slugify(text)}-${suffix}`;
      suffix += 1;
    }
    usedIds.add(id);
    heading.id = id;
    const anchorHref = docHref(path, id);
    heading.insertAdjacentHTML(
      "afterbegin",
      `<a class="heading-anchor" href="${escapeAttribute(anchorHref)}" aria-label="复制此章节链接">#</a>`
    );
    headings.push({
      level: Number(heading.tagName.slice(1)),
      text,
      id,
    });
  });

  postprocessLinks(markdownBody, path);
  addCopyButtons(markdownBody);
  markdownBody.querySelectorAll("pre code").forEach((block) => {
    if (window.hljs) {
      window.hljs.highlightElement(block);
    }
  });
  renderToc(headings);
}

function renderToc(headings) {
  const useful = headings.filter((heading) => heading.level <= 4).slice(0, 48);
  if (!useful.length) {
    elements.tocPanel.hidden = true;
    return;
  }
  elements.tocPanel.hidden = false;
  elements.tocNav.innerHTML = useful
    .map(
      (heading) => `
        <a class="toc-link depth-${heading.level}" href="${docHref(state.currentPath, heading.id)}" data-target="${escapeAttribute(heading.id)}">
          ${escapeHtml(heading.text)}
        </a>
      `
    )
    .join("");
}

function updateTocOnScroll() {
  if (!state.currentPath || elements.tocPanel.hidden) {
    return;
  }
  const headings = Array.from(elements.content.querySelectorAll(".markdown-body h2, .markdown-body h3, .markdown-body h4"));
  if (!headings.length) {
    return;
  }
  const threshold = document.querySelector(".topbar").getBoundingClientRect().height + 72;
  let active = headings[0];
  for (const heading of headings) {
    if (heading.getBoundingClientRect().top <= threshold) {
      active = heading;
    } else {
      break;
    }
  }
  elements.tocNav.querySelectorAll(".toc-link").forEach((link) => {
    link.classList.toggle("active", link.dataset.target === active.id);
  });
}

function renderPager(path) {
  const index = state.flatDocs.indexOf(path);
  const previous = index > 0 ? state.manifest.docs[state.flatDocs[index - 1]] : null;
  const next = index >= 0 && index < state.flatDocs.length - 1 ? state.manifest.docs[state.flatDocs[index + 1]] : null;
  if (!previous && !next) {
    return;
  }
  elements.content.insertAdjacentHTML(
    "beforeend",
    `
      <nav class="pager" aria-label="上一篇和下一篇">
        ${
          previous
            ? `<a class="pager-link previous" href="${docHref(previous.path)}"><small>上一篇</small><strong>${escapeHtml(previous.title)}</strong></a>`
            : "<span></span>"
        }
        ${
          next
            ? `<a class="pager-link next" href="${docHref(next.path)}"><small>下一篇</small><strong>${escapeHtml(next.title)}</strong></a>`
            : "<span></span>"
        }
      </nav>
    `
  );
}

function renderHome() {
  state.reviewActive = false;
  state.bankActive = false;
  state.currentPath = null;
  state.currentAnchor = null;
  updateActiveNav(null);
  elements.tocPanel.hidden = true;
  const stats = state.manifest.stats;
  const problemsNav = state.manifest.nav.find((section) => section.id === "problems");
  const topics = problemsNav?.topics || [];
  const startItems = state.manifest.nav.find((section) => section.id === "start")?.items || [];
  const reviewItems = [
    "LeetCode-系统复习/05-单题流程/单题推导标准卡.md",
    "学习看板/单题复习工作台.md",
    "LeetCode-系统复习/00-总入口.md",
    "LeetCode-系统复习/01-复习计划/16周弹性计划.md",
    "LeetCode-系统复习/05-单题流程/单题时间切片.md",
    "LeetCode-系统复习/07-分析法实验/README.md",
    "LeetCode-系统复习/06-学习记录/单题复习记录模板.md",
  ]
    .map((path) => state.manifest.docs[path])
    .filter(Boolean);
  const dueDocs = state.manifest.review.due.slice(0, 5).map((path) => state.manifest.docs[path]).filter(Boolean);
  const scheduledDocs = state.manifest.review.scheduled
    .slice(0, 5)
    .map((path) => state.manifest.docs[path])
    .filter(Boolean);
  const unarrangedDocs = state.manifest.review.unarranged
    .slice(0, 5)
    .map((path) => state.manifest.docs[path])
    .filter(Boolean);
  const recentDocs = state.lastOpened
    .map((path) => state.manifest.docs[path])
    .filter((doc) => doc && doc.path !== "README.md")
    .slice(0, 5);

  const nextReviewDoc = dueDocs[0] || scheduledDocs[0] || unarrangedDocs[0];
  elements.content.innerHTML = `
    <section class="home-intro">
      <p class="home-kicker">${escapeHtml(state.manifest.sourceLabel)}</p>
      <h1>先像人一样读懂题，再像计算机一样验证模型</h1>
      <p>
        先读原题、扩写成人话、留下当前困惑和纸面动作、再填对象表并手工走例子，最后用数据范围排除方向；
        确认算法以后，才进入状态、更新、不变量、代码和反例。不能反过来用方法名替代读题过程。
      </p>
      <div class="home-actions">
        <a class="primary-button" href="#/bank">
          <i data-lucide="library-big"></i>
          从官方题面开始
        </a>
        <a class="secondary-button" href="#/review">
          <i data-lucide="git-branch"></i>
          推导链复习
        </a>
        <a class="secondary-button" href="${docHref("LeetCode-系统复习/05-单题流程/单题推导标准卡.md")}">
          <i data-lucide="route"></i>
          单题推导标准卡
        </a>
        <a class="secondary-button" href="${docHref("学习看板/单题复习工作台.md")}">
          <i data-lucide="clipboard-check"></i>
          单题工作台
        </a>
        <a class="secondary-button" href="${docHref("03-资料/高效理解与回忆方法.md")}">
          <i data-lucide="brain"></i>
          高效回忆
        </a>
        <a class="secondary-button" href="${docHref("LeetCode-系统复习/00-总入口.md")}">
          <i data-lucide="repeat-2"></i>
          系统复习
        </a>
      </div>
    </section>

    <section class="home-band">
      <div class="band-head">
        <div>
          <h2>知识覆盖</h2>
          <p>数据在每次发布时从 Markdown 与属性区重新生成；文档数量不等于完整推导数量。</p>
        </div>
      </div>
      <div class="stats-grid">
        ${renderStat("本地 Hot 100 覆盖", `${state.manifest.factBank?.stats.hot100Covered || 0}/${state.manifest.factBank?.stats.hot100Total || 0}`, "题", "library-big", `事实库共 ${state.manifest.factBank?.stats.records || stats.problems} 道官方题面；本地题单仍有 ${state.manifest.factBank?.stats.hot100Missing || 0} 道未入库`)}
        ${renderStat("完整人本推导链", state.manifest.factBank?.stats.humanChainComplete || 0, "题", "list-checks", `当前 ${state.manifest.factBank?.stats.humanChainComplete || 0}/${state.manifest.factBank?.stats.records || stats.problems} 题有完整链；其余 ${state.manifest.factBank?.stats.conclusionFirst || 0} 题仍是旧式结论题解`)}
        ${renderStat("复习字段结构完整", state.manifest.factBank?.stats.reviewEntryComplete || 0, "题", "repeat-2", "只说明字段存在，不代表已经实际复习，也不代表本人能够闭卷重现")}
        ${renderStat("核心模型", stats.core, "张", "boxes", "负责快速理解和复述")}
        ${renderStat("完整建模", stats.models, "篇", "network", "保留试错、证明与迁移")}
        ${renderStat("Java 速查", stats.java, "页", "coffee", "集合、队列、比较器与工具")}
        ${renderStat("复习资料", stats.reviews, "篇", "book-open-check", "计划、方法、记录与练习流程")}
      </div>
    </section>

    <section class="home-band home-columns">
      <div>
        <div class="band-head">
          <div>
            <h2>单题复习</h2>
            <p>先重建人的判断过程，再验证算法和代码。</p>
          </div>
          <a href="#/review">打开推导链复习</a>
        </div>
        <div class="link-list">
          ${reviewItems.map((item, index) => renderHomeLink(item, index)).join("")}
        </div>
      </div>
      <div>
        <div class="band-head">
          <div>
            <h2>怎样确认一段真的通过</h2>
            <p>能说出“我为什么想到”与能运行代码同样重要。</p>
          </div>
        </div>
        <div class="review-evidence-list">
          <div><span>扩写</span><p>先照抄原句，再补全所指、执行者、第一步、停止条件和交回内容。</p></div>
          <div><span>手算</span><p>不跳步骤走完最小例子，并说清重复劳动在哪里。</p></div>
          <div><span>选向</span><p>用操作需求和数据预算比较候选方案，不靠标签猜方法。</p></div>
          <div><span>重建</span><p>闭卷重建状态、更新顺序、不变量、Java 和自己的检查输入。</p></div>
        </div>
        <div class="home-note compact">
          <strong>排期只是回访提醒</strong>
          ${
            nextReviewDoc
              ? `当前可优先回看「${escapeHtml(cleanProblemTitle(nextReviewDoc.title))}」，也可以从任意一道题开始完整链。`
              : "从题库任选一道题，先判断这条链是否真的能被重新生成。"
          }
        </div>
      </div>
    </section>

    <section class="home-band home-columns">
      <div>
        <div class="band-head">
          <div>
            <h2>快速入口</h2>
            <p>按学习任务选择入口，而不是从目录里反复寻找。</p>
          </div>
        </div>
        <div class="link-list">
          ${startItems.map((item, index) => renderHomeLink(item, index)).join("")}
        </div>
      </div>
      <div>
        <div class="band-head">
          <div>
            <h2>最近打开</h2>
            <p>仅保存在当前浏览器，用于接续上一次工作。</p>
          </div>
        </div>
        ${
          recentDocs.length
            ? `<div class="link-list">${recentDocs.map((item, index) => renderHomeLink(item, index)).join("")}</div>`
            : `
              <div class="home-note">
                <strong>还没有最近记录</strong>
                打开一道题目文档或核心模型后，这里会显示当前浏览器里的访问顺序。
              </div>
            `
        }
      </div>
    </section>

    <section class="home-band">
      <div class="band-head">
        <div>
          <h2>按主题浏览</h2>
          <p>物理目录代表主要模型，标签和状态仍保留在 Markdown 属性区。</p>
        </div>
        <a href="${docHref("README.md")}">查看完整题单</a>
      </div>
      <div class="topic-cloud">
        ${topics
          .map(
            (topic) => `
              <a class="topic-chip" href="${docHref(topic.items[0]?.path || "README.md")}">
                ${escapeHtml(topic.label)}
                <b>${topic.items.length}</b>
              </a>
            `
          )
          .join("")}
      </div>
    </section>
  `;
  document.title = `${state.manifest.title} · ${state.manifest.subtitle}`;
  window.scrollTo({ top: 0, behavior: "auto" });
  refreshIcons();
}

function renderStat(label, value, unit, icon, note) {
  return `
    <div class="stat">
      <span class="stat-label"><i data-lucide="${icon}"></i>${escapeHtml(label)}</span>
      <span class="stat-value">${value}<small> ${escapeHtml(unit)}</small></span>
      <span class="stat-note">${escapeHtml(note)}</span>
    </div>
  `;
}

function renderHomeLink(item, index) {
  return `
    <a class="link-row" href="${docHref(item.path)}">
      <span class="link-index">${String(index + 1).padStart(2, "0")}</span>
      <span class="link-copy">
        <strong>${escapeHtml(item.title)}</strong>
        <small>${escapeHtml(item.categoryLabel || item.topic || "")}</small>
      </span>
      <i data-lucide="arrow-right"></i>
    </a>
  `;
}

function handoffAnchorId(handoff, prefix = "handoff") {
  return `${prefix}-${handoff.index}`;
}

function renderHandoffField(label, text, className, icon) {
  return `
    <div class="handoff-field ${className || ""}">
      <span><i data-lucide="${icon}"></i>${escapeHtml(label)}</span>
      <p>${escapeHtml(text)}</p>
    </div>
  `;
}

function renderLiveHandoffCard(handoff, options = {}) {
  const compact = options.compact === true;
  const position = Number(handoff.index) - 1;
  const previous = position > 0 ? HANDOFFS[position - 1] : null;
  const narrativeType = handoff.narrativeType || "事后重建";
  const previousEvidence = previous
    ? previous.evidence
    : "原题、示例和返回要求已经分开，范围、标签和题解仍遮住";
  const previousAnswer = previous
    ? previous.only
    : "可以逐句确认题目给了什么、要交回什么，以及示例怎样走";
  const previousGap = previous
    ? previous.cannot
    : "还不能把静态题面变成一个人可以照着执行的动作";
  return `
    <article class="handoff-card handoff-card-live${compact ? " handoff-card-compact" : ""}" id="${handoffAnchorId(handoff)}" data-live-handoff="true">
      <header class="handoff-card-head">
        <span class="handoff-index">${escapeHtml(handoff.index)}</span>
        <div>
          <p class="handoff-stage">${escapeHtml(handoff.stage)} · ${escapeHtml(handoff.stageTitle)}</p>
          <h3>${escapeHtml(handoff.title)}</h3>
        </div>
      </header>
      <div class="handoff-fields handoff-live-fields">
        ${renderHandoffField("现场类型", narrativeType, "handoff-field-mode", "badge-check")}
        ${renderHandoffField("上一份证据", previousEvidence, "handoff-field-previous", "archive")}
        ${renderHandoffField("它已经能回答", previousAnswer, "handoff-field-only", "circle-check")}
        ${renderHandoffField("它仍然不能回答", previousGap, "handoff-field-cannot", "circle-slash-2")}
        ${renderHandoffField("本步由上一份证据逼出的疑问", handoff.question, "handoff-field-question", "message-circle-question")}
        ${renderHandoffField("纸上动作", handoff.paper, "handoff-field-paper", "pencil-line")}
        ${renderHandoffField("新增证据", handoff.evidence, "handoff-field-evidence", "file-check-2")}
        ${renderHandoffField("新增证据仍不能回答", handoff.cannot, "handoff-field-cannot", "circle-slash-2")}
        ${renderHandoffField("证据不足退回", handoff.returnTo, "handoff-field-return", "corner-up-left")}
      </div>
      <p class="handoff-blocked">
        <i data-lucide="shield-x"></i>
        <span><strong>这一段仍不能提前出现：</strong>${escapeHtml(handoff.blocked)}</span>
      </p>
    </article>
  `;
}

function renderCompleteHandoffCard(handoff, options = {}) {
  const compact = options.compact === true;
  const idPrefix = options.idPrefix || "handoff-complete";
  return `
    <article class="handoff-card handoff-card-complete${compact ? " handoff-card-compact" : ""}" id="${handoffAnchorId(handoff, idPrefix)}" data-retrospective-handoff="true">
      <header class="handoff-card-head">
        <span class="handoff-index">${escapeHtml(handoff.index)}</span>
        <div>
          <p class="handoff-stage">${escapeHtml(handoff.stage)} · ${escapeHtml(handoff.stageTitle)}</p>
          <h3>${escapeHtml(handoff.title)}</h3>
        </div>
      </header>
      <div class="handoff-fields handoff-retrospective-fields">
        ${renderHandoffField("本步由上一份证据逼出的疑问", handoff.question, "handoff-field-question", "message-circle-question")}
        ${renderHandoffField("为什么这个疑问现在才出现", handoff.whyNow, "handoff-field-why", "clock-3")}
        ${renderHandoffField("纸上实际做了什么", handoff.paper, "handoff-field-paper", "pencil-line")}
        ${renderHandoffField("做完后新增了什么证据", handoff.evidence, "handoff-field-evidence", "file-check-2")}
        ${renderHandoffField("这份证据只能说明什么", handoff.only, "handoff-field-only", "circle-check")}
        ${renderHandoffField("它还不能说明什么", handoff.cannot, "handoff-field-cannot", "circle-slash-2")}
        ${renderHandoffField("因此下一问只能是什么", handoff.nextQuestion, "handoff-field-next", "arrow-down")}
        ${renderHandoffField("回答它需要什么证据", handoff.nextEvidence, "handoff-field-next-evidence", "scan-search")}
        ${renderHandoffField("如果答不出，退回哪里", handoff.returnTo, "handoff-field-return", "corner-up-left")}
      </div>
      <p class="handoff-blocked">
        <i data-lucide="shield-x"></i>
        <span><strong>这一段仍不能提前出现：</strong>${escapeHtml(handoff.blocked)}</span>
      </p>
    </article>
  `;
}

function renderReviewCenter(query = null) {
  state.reviewActive = true;
  state.bankActive = false;
  state.currentPath = null;
  state.currentAnchor = null;
  elements.tocPanel.hidden = true;
  if (query?.get("status")) {
    state.reviewFilter = normalizeReviewFilter(query.get("status"));
  } else if (query?.get("query")) {
    state.reviewFilter = "all";
  } else if (query?.get("pick") === "1") {
    state.reviewFilter = "all";
  }
  if (query?.get("query")) {
    state.reviewQuery = query.get("query");
  }
  updateActiveNav(null);

  const review = state.manifest.review;
  const pickerOpen = query?.get("pick") === "1";
  const suggestedPath =
    review.due[0] ||
    review.upcoming[0] ||
    review.unarranged[0] ||
    review.reviewed[0];
  const suggested = suggestedPath ? state.manifest.docs[suggestedPath] : null;

  elements.content.innerHTML = `
    <section class="review-center">
      <header class="review-hero">
        <p class="review-eyebrow"><i data-lucide="git-branch"></i>人类读题与算法确认</p>
        <h1>拿一张现场纸，按人真正会想到的顺序得到答案</h1>
        <p>
          开始前先遮住数据范围、标签、题解和讨论区。只读题意、示例和返回要求，然后依次留下题目事实、
          可执行人话、对象表、逐行手算、第一次变化、范围预算、第二次变化、方向确认和实现链。
          数据范围只回答“当前慢过程是否超预算、哪些复杂度家族先排除”，不能直接回答“该用哪个算法”。
          九个字段是整条现场走完后的证据留痕，不是开始前要背的表格。
        </p>
        <ol class="review-causal-path" aria-label="从小白读题到确认算法方向的九次交接">
          <li><span>01</span><strong>读题</strong><p>题目给了我什么，要我交回什么？</p></li>
          <li><span>02</span><strong>人话动作</strong><p>一个人先拿什么，反复做什么，何时停？</p></li>
          <li><span>03</span><strong>对象</strong><p>两个相同的值，是不是同一个对象？</p></li>
          <li><span>04</span><strong>笨过程</strong><p>最直接的人类办法怎样完整走一遍？</p></li>
          <li><span>05</span><strong>第一次变化</strong><p>哪一刻什么变了，答案何时算定？</p></li>
          <li><span>06</span><strong>范围预算</strong><p>最坏重复多少，哪些复杂度家族先排除？</p></li>
          <li><span>07</span><strong>第二次变化</strong><p>哪份信息重复、失效、复用或必须保序？</p></li>
          <li><span>08</span><strong>方向确认</strong><p>哪个候选能承担操作，另一个为什么不够？</p></li>
          <li><span>09</span><strong>思维链</strong><p>对象怎样变成状态、顺序、不变量和代码？</p></li>
        </ol>
        <div class="review-hero-actions">
          ${
            suggested
              ? `<a class="primary-button" href="${docHref(suggested.path)}">
                  <i data-lucide="book-open-check"></i>
                  从「${escapeHtml(cleanProblemTitle(suggested.title))}」按九次交接重建
                </a>`
              : ""
          }
          <a class="secondary-button" href="#/review?pick=1">
            <i data-lucide="list-filter"></i>自己选择题目
          </a>
          <a class="secondary-button" href="${docHref("学习看板/单题复习工作台.md")}">
            <i data-lucide="list-checks"></i>记录本轮断点
          </a>
          <a class="secondary-button" href="${docHref("LeetCode-系统复习/05-单题流程/单题推导标准卡.md")}">
            <i data-lucide="clipboard-list"></i>单题推导标准卡
          </a>
          <a class="secondary-button" href="${docHref("LeetCode-系统复习/05-单题流程/小白读题现场示范.md")}">
            <i data-lucide="message-circle-more"></i>小白现场示范
          </a>
          <a class="secondary-button" href="${docHref("LeetCode-系统复习/05-单题流程/人类推导样板与评分.md")}">
            <i data-lucide="notebook-tabs"></i>推导样板
          </a>
          <a class="secondary-button" href="${docHref("03-资料/高效理解与回忆方法.md")}">
            <i data-lucide="brain"></i>理解与回忆方法
          </a>
        </div>
      </header>

      <section class="review-chain-section review-live-main" aria-label="现场九字段证据边界">
        <div class="review-section-head">
          <div>
            <h2>每次换动作，现场只填九项证据</h2>
            <p>
              九项不是九道可跳过的题：上一份证据先确定，缺口才生成当前疑问；纸面动作完成以后，
              再记录新增证据和它仍不能回答的边界。后面的方法名、代码和答案不能倒着替前面补证。
            </p>
          </div>
          <span class="review-chain-count">现场 · 9 字段</span>
        </div>
        ${renderLiveGenerationRules()}
      </section>

      <section class="review-chain-section review-keyword-main" aria-label="题面关键词到纸面证据">
        <div class="review-section-head">
          <div>
            <h2>题面里的词只会逼出下一问，不会直接报算法</h2>
            <p>
              真正影响执行的词，先用来发现当前理解缺了什么。做一个纸面动作，拿到一份能指回原句或
              最小例子的证据，才允许继续；关键词本身不能证明保存什么，更不能证明算法方向。
            </p>
          </div>
          <span class="review-chain-count">关键词 · 缺口 · 证据</span>
        </div>
        ${renderKeywordTriggerTable()}
      </section>

      <section class="review-chain-section review-handoff-main" aria-label="七阶段九次交接唯一主线">
        <div class="review-section-head">
          <div>
            <h2>唯一现场：七阶段、九次交接</h2>
            <p>
              阶段 3 不是一句“分析题意”，而是三次独立交接。交接 1 到 7 只产生题目事实、人工过程、
              第一次变化、预算和第二次变化；交接 8 才把具体候选放上桌；交接 9 才写完整状态和代码。
            </p>
          </div>
          <span class="review-chain-count">9 次交接 · 1 条证据链</span>
        </div>
        <div class="handoff-list">
          ${HANDOFFS.map((handoff) => renderLiveHandoffCard(handoff)).join("")}
        </div>
      </section>

      <details class="handoff-demo" open>
        <summary>
          <span>
            <strong>两数之和：沿九次交接重新生成答案</strong>
            <small>重点不是“用映射”这个结论，而是每次交接为什么现在才轮到它。</small>
          </span>
          <i data-lucide="chevron-down"></i>
        </summary>
        <ol class="handoff-demo-list">
          ${TWO_SUM_NINE_HANDOFF_DEMO.map(
            (step, index) => `
              <li>
                <span>${HANDOFFS[index].index}</span>
                <div>
                  <small>${escapeHtml(HANDOFFS[index].stage)} · ${escapeHtml(HANDOFFS[index].stageTitle)}</small>
                  <strong>${escapeHtml(step.title)}</strong>
                  <p>${escapeHtml(step.text)}</p>
                  <em>${escapeHtml(step.transition)}</em>
                </div>
              </li>
            `,
          ).join("")}
        </ol>
      </details>

      <details class="review-diagnostics">
        <summary>
          <span>
            <strong>完成后诊断工具</strong>
            <small>九字段留痕、九问、动作表、验收、来源和反写检查只用来定位最早断点，不是第二条解题主线。</small>
          </span>
          <i data-lucide="chevron-down"></i>
        </summary>
        <div class="review-diagnostics-body">
          <section class="review-chain-section" aria-label="完成后的九字段留痕">
            <div class="review-section-head">
              <div>
                <h2>完成后九字段留痕：逐次交接复盘</h2>
                <p>
                  只有整题走完，才把每次现场记录提取成这九项。它检查的是“下一问为什么现在才出现”，
                  不是开始前照着填写的任务清单。
                </p>
              </div>
              <span class="review-chain-count">复盘 · 9 字段 × 9 交接</span>
            </div>
            <div class="handoff-list handoff-complete-list">
              ${HANDOFFS.map((handoff) => renderCompleteHandoffCard(handoff, { compact: true, idPrefix: "handoff-complete" })).join("")}
            </div>
          </section>

          <section class="review-chain-section" aria-label="完成后的九问复核">
            <div class="review-section-head">
              <div>
                <h2>完成后的九问复核</h2>
                <p>
                  先从已经留下的现场证据定位最早空缺，再把问题对回那次交接。
                  这里只做事后查漏，问题本身不推进现场。
                </p>
              </div>
              <span class="review-chain-count">事后查漏 · 9 个问题</span>
            </div>
            ${renderBeginnerQuestionCard()}
          </section>

          <section class="review-chain-section" aria-label="小白起步动作表">
            <div class="review-section-head">
              <div>
                <h2>卡住时先做哪一个纸面动作</h2>
                <p>
                  只处理最早空缺。做完动作后必须多出一份可核对证据；没有形成候选就写“没有形成候选”，
                  没有发生转折就写“没有发生转折”。
                </p>
              </div>
              <span class="review-chain-count">动作 → 证据</span>
            </div>
            ${renderBeginnerActionTable()}
          </section>

          <section class="review-chain-section" aria-label="人类解题验收标准">
            <div class="review-section-head">
              <div>
                <h2>人类解题验收标准</h2>
                <p>先验收九次交接是否留下证据，再检查下一问是否由上一份证据逼出，最后确认代码能否逐段回到人工过程。</p>
              </div>
              <span class="review-chain-count">9 次交接 · 7 项自然可达 · 3 条硬规则</span>
            </div>
            ${renderHumanAcceptanceStandard()}
            ${renderNaturalReachabilityChecks()}
            ${renderAcceptanceStates()}
            <div class="review-live-gates" aria-label="人类解题验收三条硬规则">
              ${HUMAN_ACCEPTANCE_RULES.map(
                (rule) => `
                  <div>
                    <span>${escapeHtml(rule.index)}</span>
                    <strong>${escapeHtml(rule.title)}</strong>
                    <p>${escapeHtml(rule.text)}</p>
                  </div>
                `,
              ).join("")}
            </div>
          </section>

          <section class="review-chain-section" aria-label="证据来源与反写检查">
            <div class="review-section-head">
              <div>
                <h2>完成后的证据检查</h2>
                <p>
                  原句、手算、预算、候选假设和设计选择各自只能证明自己的部分；后面的代码不能替前面缺失的证据作证。
                </p>
              </div>
              <span class="review-chain-count">来源边界 · 反写检查</span>
            </div>
            ${renderReadingHardGates()}
            <div class="review-chain-frame">
              <span>写完后再反写一次</span>
              <p>
                1. 隐藏最终方法名后，整条推导是否仍然成立？
                2. 删掉当前证据后，下一问是否自然消失？
                如果证据没了，下一问还照常存在，说明它来自答案而不是现场。
              </p>
            </div>
          </section>

          <section class="review-chain-section" aria-label="交接之后的状态和代码检查">
            <div class="review-section-head">
              <div>
                <h2>交接 9 之后再检查状态、顺序和代码</h2>
                <p>
                  这里不生成新的算法方向。它只检查变量能否回到题目对象、更新顺序是否有反例、
                  不变量能否解释不漏不多，以及闭卷后能否重建。
                </p>
              </div>
              <span class="review-chain-count">实现检查 · 8 个确认点</span>
            </div>
            <ol class="review-chain">
              ${ALGORITHM_CHAIN_STEPS.map(renderReviewChainStep).join("")}
            </ol>
          </section>
        </div>
      </details>

      <section class="review-evidence" aria-label="怎样确认一轮真的完成">
        <div class="review-section-head">
          <div>
            <h2>一轮真正完成时，留下的是四类能力</h2>
            <p>不按题量或速度评价。只看这轮能否扩写、手算、解释方向并闭卷重建。</p>
          </div>
        </div>
        <div class="review-evidence-grid">
          <div><span>01</span><strong>能扩写</strong><p>先保留原句，再把所指、动作、停止条件和交回内容逐项说清。</p></div>
          <div><span>02</span><strong>能手算</strong><p>最笨过程能换一个最小例子重走，第一次变化有证据。</p></div>
          <div><span>03</span><strong>能解释方向</strong><p>候选从操作和预算长出来，取舍与失效条件说得清。</p></div>
          <div><span>04</span><strong>能重建</strong><p>状态、更新顺序、不变量和代码能逐段回到人工过程。</p></div>
        </div>
      </section>

      <section class="review-rules" aria-label="复习停止与推进规则">
        <div>
          <span><i data-lucide="scan-search"></i>先想人怎么做</span>
          <h3>不从方法名倒推过程</h3>
          <p>不能扩写或不走完例子时，先停在这里。看题解也只补最早缺失的对象、动作或变化。</p>
        </div>
        <div>
          <span><i data-lucide="gauge"></i>范围先算预算</span>
          <h3>候选池不等于算法答案</h3>
          <p>先分开官方约束、操作预算和复杂度家族；方法记忆放进六项待验证方向，再由重复操作、候选寿命和变化方式确认方向。</p>
        </div>
        <div>
          <span><i data-lucide="badge-check"></i>证据验收</span>
          <h3>方向与代码都要能解释</h3>
          <p>通过条件是九次交接留下证据，并能闭卷重建判断、伪代码、Java 和检查输入。</p>
        </div>
      </section>

      <details class="review-picker" ${pickerOpen ? "open" : ""}>
        <summary>
          <span>
            <strong>选题辅助</strong>
            <small>日期、阶段和次数只帮助决定从哪里开始，不评价这一轮学得怎样。</small>
          </span>
          <i data-lucide="chevron-down"></i>
        </summary>
        <section class="review-picker-body">
          <div class="review-controls">
            <label class="review-search-control">
              <i data-lucide="search"></i>
              <input id="review-query" type="search" value="${escapeAttribute(state.reviewQuery)}" placeholder="题名、主题或错因">
            </label>
            <label>
              <span>回访范围</span>
              <select id="review-status-filter">
                ${renderReviewOption("all", "全部题目", state.reviewFilter)}
                ${renderReviewOption("due", "今日提醒", state.reviewFilter)}
                ${renderReviewOption("scheduled", "全部已排期", state.reviewFilter)}
                ${renderReviewOption("upcoming", "未来排期", state.reviewFilter)}
                ${renderReviewOption("unarranged", "尚未排期", state.reviewFilter)}
                ${renderReviewOption("reviewed", "已复习", state.reviewFilter)}
              </select>
            </label>
            <label>
              <span>优先级</span>
              <select id="review-priority-filter">
                ${renderReviewOption("all", "全部", state.reviewPriority)}
                ${renderReviewOption("P0", "P0", state.reviewPriority)}
                ${renderReviewOption("P1", "P1", state.reviewPriority)}
                ${renderReviewOption("P2", "P2", state.reviewPriority)}
              </select>
            </label>
            <label>
              <span>难度</span>
              <select id="review-difficulty-filter">
                ${renderReviewOption("all", "全部", state.reviewDifficulty)}
                ${renderReviewOption("Easy", "简单", state.reviewDifficulty)}
                ${renderReviewOption("Medium", "中等", state.reviewDifficulty)}
                ${renderReviewOption("Hard", "困难", state.reviewDifficulty)}
              </select>
            </label>
          </div>
          <div id="review-queue" class="review-queue" aria-live="polite">
            ${renderReviewQueue()}
          </div>
        </section>
      </details>
    </section>
  `;

  document.title = `七阶段九交接 · ${state.manifest.title}`;
  window.scrollTo({ top: 0, behavior: "auto" });
  refreshIcons();
}

function renderBeginnerQuestionCard() {
  return `
    <ol class="beginner-question-list">
      ${BEGINNER_QUESTION_CARD.map(
        (item) => `
          <li>
            <div class="beginner-question-stage">
              <span>${escapeHtml(item.index)}</span>
              <strong>${escapeHtml(item.stage)}</strong>
              <p>“${escapeHtml(item.ask)}”</p>
            </div>
            <div class="beginner-question-gap">
              <strong><i data-lucide="scan-search"></i>为什么现在只问这一问</strong>
              <p>${escapeHtml(item.gap)}</p>
            </div>
            <div class="beginner-question-contract">
              <div class="beginner-question-evidence">
                <strong><i data-lucide="circle-check"></i>过关证据</strong>
                <p>${escapeHtml(item.evidence)}</p>
              </div>
              <div class="beginner-question-unlock">
                <strong><i data-lucide="lock-open"></i>答完只多出</strong>
                <p>${escapeHtml(item.unlock)}</p>
              </div>
              <div class="beginner-question-blocked">
                <strong><i data-lucide="circle-slash-2"></i>仍不能出现</strong>
                <p>${escapeHtml(item.blocked)}</p>
              </div>
            </div>
          </li>
        `,
      ).join("")}
    </ol>
  `;
}

function renderBeginnerActionTable() {
  return `
    <ol class="beginner-action-list">
      ${BEGINNER_ACTION_STEPS.map(
        (item, index) => `
          <li>
            <div class="beginner-action-gap">
              <span>${String(index + 1).padStart(2, "0")}</span>
              <strong>${escapeHtml(item.gap)}</strong>
            </div>
            <div>
              <strong>现在先做</strong>
              <p>${escapeHtml(item.action)}</p>
            </div>
            <div>
              <strong>做完多出的证据</strong>
              <p>${escapeHtml(item.evidence)}</p>
            </div>
            <div>
              <strong>仍然不能做</strong>
              <p>${escapeHtml(item.blocked)}</p>
            </div>
          </li>
        `,
      ).join("")}
    </ol>
  `;
}

function renderKeywordTriggerTable() {
  return `
    <div class="keyword-trigger-table" role="table" aria-label="题面关键词到纸面证据的触发表">
      <div class="keyword-trigger-row keyword-trigger-header" role="row">
        <span role="columnheader">题面现象</span>
        <span role="columnheader">当前缺口</span>
        <span role="columnheader">现在只做的纸面动作</span>
        <span role="columnheader">做完新增的证据</span>
        <span role="columnheader">仍然不能回答</span>
      </div>
      ${KEYWORD_TRIGGERS.map(
        (item) => `
          <div class="keyword-trigger-row" role="row">
            <strong role="cell" data-label="题面现象">${escapeHtml(item.keyword)}</strong>
            <p role="cell" data-label="当前缺口">${escapeHtml(item.gap)}</p>
            <p role="cell" data-label="现在只做的纸面动作">${escapeHtml(item.action)}</p>
            <p role="cell" data-label="做完新增的证据">${escapeHtml(item.evidence)}</p>
            <p role="cell" data-label="仍然不能回答">${escapeHtml(item.still)}</p>
          </div>
        `,
      ).join("")}
    </div>
    <p class="keyword-trigger-note">
      关键词只负责暴露当前缺口，不负责宣布算法。忽略它不会改变任何纸面动作时，先记下但不补作用；
      如果会改变答案位置、停止时刻或对象寿命，就必须在当前交接留下证据。
    </p>
  `;
}

function renderHumanAcceptanceStandard() {
  return `
    <ol class="beginner-live-list beginner-acceptance-list">
      ${HANDOFFS.map(
        (item) => `
          <li>
            <div class="beginner-live-head">
              <span>${escapeHtml(item.index)}</span>
              <strong>${escapeHtml(item.stage)} · ${escapeHtml(item.stageTitle)}</strong>
            </div>
            <div class="beginner-live-grid beginner-acceptance-grid">
              <div class="beginner-live-cell beginner-acceptance-cell">
                <strong>进入条件</strong>
                <p>${escapeHtml(item.whyNow)}</p>
              </div>
              <div class="beginner-live-cell beginner-acceptance-cell">
                <strong>本步唯一任务</strong>
                <p>${escapeHtml(item.paper)}</p>
              </div>
              <div class="beginner-live-cell beginner-live-evidence beginner-acceptance-cell">
                <strong>通过时必须留下</strong>
                <p>${escapeHtml(item.evidence)}</p>
              </div>
              <div class="beginner-live-cell beginner-live-blocked beginner-acceptance-cell">
                <strong>仍禁止出现</strong>
                <p>${escapeHtml(item.blocked)}</p>
              </div>
              <div class="beginner-live-cell beginner-live-next beginner-acceptance-cell">
                <strong>说不通退回</strong>
                <p>${escapeHtml(item.returnTo)}</p>
              </div>
            </div>
          </li>
        `,
      ).join("")}
    </ol>
  `;
}

function renderNaturalReachabilityChecks() {
  return `
    <div class="review-chain-frame">
      <span>小白自然可达：不新增阶段</span>
      <p>
        遮住当前交接后面的全部内容，只留上一份产物。这里检查下一问是否由上一份证据逼出，
        不改变七阶段、九交接；没有发生转折就写“没有发生转折”，不补造“我一开始以为”。
      </p>
    </div>
    <div class="review-live-gates review-natural-checks" aria-label="小白自然可达七项检查">
      ${NATURAL_REACHABILITY_CHECKS.map(
        (item) => `
          <div>
            <span>${escapeHtml(item.index)}</span>
            <strong>${escapeHtml(item.title)}</strong>
            <p>${escapeHtml(item.text)}</p>
          </div>
        `,
      ).join("")}
    </div>
    <div class="review-swap-table" role="table" aria-label="最小条件替换检查">
      <div class="review-swap-row review-swap-header" role="row">
        <span role="columnheader">原条件</span>
        <span role="columnheader">只改一个条件</span>
        <span role="columnheader">最早失效的位置</span>
        <span role="columnheader">为什么不能照搬</span>
      </div>
      ${NATURAL_CONDITION_SWAPS.map(
        (item) => `
          <div class="review-swap-row" role="row">
            <strong role="cell" data-label="原条件">${escapeHtml(item.original)}</strong>
            <span role="cell" data-label="只改一个条件">${escapeHtml(item.changed)}</span>
            <span role="cell" data-label="最早失效的位置">${escapeHtml(item.failure)}</span>
            <p role="cell" data-label="为什么不能照搬">${escapeHtml(item.reason)}</p>
          </div>
        `,
      ).join("")}
    </div>
    <p class="keyword-trigger-note">
      最小条件替换只检查迁移，不要求每题制造错误。两组检查都通过，才算这次交接通过。
    </p>
  `;
}

function renderAcceptanceStates() {
  return `
    <div class="review-live-gates review-acceptance-states" aria-label="人类解题验收的四种状态">
      ${ACCEPTANCE_STATES.map(
        (item) => `
          <div>
            <span>${escapeHtml(item.index)}</span>
            <strong>${escapeHtml(item.title)}</strong>
            <p>${escapeHtml(item.text)}</p>
          </div>
        `,
      ).join("")}
    </div>
  `;
}

function renderReadingHardGates() {
  return `
    <div class="review-live-gates">
      ${READING_HARD_GATES.map(
        (gate) => `
          <div>
            <span>${escapeHtml(gate.index)}</span>
            <strong>${escapeHtml(gate.title)}</strong>
            <p>${escapeHtml(gate.text)}</p>
          </div>
        `,
      ).join("")}
    </div>
    <div class="review-source-rules">
      <div class="review-source-rules-head">
        <strong>每一步的结论必须有来源</strong>
        <span>来源指这一步凭什么可以这样说，不是参考文献</span>
      </div>
      ${READING_SOURCE_RULES.map(
        ([source, proves, cannot]) => `
          <div class="review-source-rule">
            <strong>${escapeHtml(source)}</strong>
            <span>${escapeHtml(proves)}</span>
            <small>不能证明：${escapeHtml(cannot)}</small>
          </div>
        `,
      ).join("")}
    </div>
  `;
}

function renderLiveGenerationRules() {
  return `
    <div class="review-live-gates review-live-gates-nine">
      ${LIVE_GENERATION_RULES.map(
        (rule) => `
          <div>
            <span>${escapeHtml(rule.index)}</span>
            <strong>${escapeHtml(rule.title)}</strong>
            <p>${escapeHtml(rule.text)}</p>
          </div>
        `,
      ).join("")}
    </div>
  `;
}

function renderReviewChainStep(step) {
  const allowed = Array.isArray(step.allowed) ? step.allowed.join("；") : step.allowed;
  const hasStageContract = Boolean(step.entry || allowed || step.blocked);
  return `
    <li>
      <span class="review-chain-index">${escapeHtml(step.index)}</span>
      <div class="review-chain-body">
        <h3>${escapeHtml(step.title)}</h3>
        <p>${escapeHtml(step.question)}</p>
        <div class="review-chain-novice">
          <strong><i data-lucide="user-round"></i>小白的自然反应</strong>
          <span>${escapeHtml(step.novice)}</span>
        </div>
        <ul class="review-chain-must">
          ${step.must.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}
        </ul>
        <div class="review-chain-frame">
          <span>这一段至少能完整说出</span>
          <p>${escapeHtml(step.frame)}</p>
        </div>
        ${
          hasStageContract
            ? `<div class="review-chain-contract">
                <div>
                  <strong>进入条件</strong>
                  <span>${escapeHtml(step.entry || "先完成上一段留下的证据门槛。")}</span>
                </div>
                <div>
                  <strong>允许产物</strong>
                  <span>${escapeHtml(allowed || "只留下当前这一段能产生的证据。")}</span>
                </div>
                <div>
                  <strong>禁止产物</strong>
                  <span>${escapeHtml(step.blocked || step.reject)}</span>
                </div>
              </div>`
            : ""
        }
        <div class="review-chain-reject">
          <strong><i data-lucide="circle-x"></i>没有通过</strong>
          <span>${escapeHtml(step.reject)}</span>
        </div>
        ${
          step.returnTo
            ? `<div class="review-chain-return">
                <strong><i data-lucide="arrow-left"></i>说不清就退回</strong>
                <span>${escapeHtml(step.returnTo)}</span>
              </div>`
            : ""
        }
      </div>
    </li>
  `;
}

function renderReviewOption(value, label, selected) {
  return `<option value="${escapeAttribute(value)}" ${value === selected ? "selected" : ""}>${escapeHtml(label)}</option>`;
}

function normalizeReviewFilter(value) {
  return ["all", "due", "scheduled", "upcoming", "unarranged", "reviewed"].includes(value) ? value : "due";
}

function reviewStatusClass(status) {
  return {
    未安排: "unarranged",
    待复习: "scheduled",
    已复习: "reviewed",
  }[status] || "unarranged";
}

function renderReviewQueue() {
  const docs = filteredReviewDocs();
  if (!docs.length) {
    return `
      <div class="review-empty">
        <i data-lucide="list-filter"></i>
        <strong>当前筛选下没有题目</strong>
        <p>这不是前面的进度欠账。换一个队列，或直接打开单题复习工作台开始。</p>
      </div>
    `;
  }
  return docs
    .map((doc) => {
      const status = doc.reviewStatus || "未安排";
      const attempts = Number.isInteger(doc.independentAttempts) ? doc.independentAttempts : 0;
      const errors = Array.isArray(doc.errorTags) && doc.errorTags.length ? doc.errorTags.join("、") : "暂无错因";
      return `
        <a class="review-queue-row" href="${docHref(doc.path)}">
          <span class="review-priority review-priority-${escapeAttribute(doc.priority || "P2")}">${escapeHtml(doc.priority || "P?")}</span>
          <span class="review-queue-main">
            <strong>${escapeHtml(cleanProblemTitle(doc.title))}</strong>
            <small>${escapeHtml(doc.topic || "未分类")} · ${escapeHtml(difficultyLabel(doc.difficulty))} · ${escapeHtml(doc.mastery || "未学")}</small>
          </span>
          <span class="review-queue-status">
            <span><i class="review-status-dot review-status-${reviewStatusClass(status)}"></i>${escapeHtml(status)}</span>
            <small>${escapeHtml(doc.nextReview || "未排期")}</small>
          </span>
          <span class="review-queue-evidence">
            <span>独立 ${attempts} 次</span>
            <small>${escapeHtml(errors)}</small>
          </span>
          <i data-lucide="arrow-up-right"></i>
        </a>
      `;
    })
    .join("");
}

function filteredReviewDocs() {
  const review = state.manifest.review;
  const paths = review[state.reviewFilter] || [];
  const query = normalizeText(state.reviewQuery);
  return paths
    .map((path) => state.manifest.docs[path])
    .filter(Boolean)
    .filter((doc) => state.reviewPriority === "all" || doc.priority === state.reviewPriority)
    .filter((doc) => state.reviewDifficulty === "all" || doc.difficulty === state.reviewDifficulty)
    .filter((doc) => {
      if (!query) {
        return true;
      }
      return normalizeText(
        [
          doc.title,
          doc.topic,
          doc.primaryPattern,
          doc.mastery,
          ...(doc.errorTags || []),
        ].join(" ")
      ).includes(query);
    });
}

function difficultyLabel(value) {
  return {
    Easy: "简单",
    Medium: "中等",
    Hard: "困难",
  }[value] || value || "难度未知";
}

async function renderFactBank(query = new URLSearchParams()) {
  state.bankActive = true;
  state.reviewActive = false;
  state.currentPath = null;
  state.currentAnchor = null;
  elements.tocPanel.hidden = true;
  updateActiveNav();

  state.bankView = normalizeBankView(query.get("view") || "official");
  state.bankGroup = query.get("group") || "all";
  state.bankQuery = query.get("q") || "";
  state.bankDifficulty = normalizeBankDifficulty(query.get("difficulty"));
  state.bankStage = normalizeBankStage(query.get("stage"));
  state.bankHandoff = state.bankStage === 3 ? normalizeBankHandoff(query.get("handoff")) : 3;
  state.bankMode = normalizeBankMode(query.get("mode"));
  state.bankBlindAttemptNew = query.get("attempt") === "new";
  state.bankDetailActive = Number(query.get("id")) > 0;
  document.body.classList.toggle(
    "bank-stage-focus",
    state.bankDetailActive && (state.bankStage < 6 || state.bankMode === "blind")
  );
  const selectedId = Number(query.get("id"));
  const requestId = ++state.factBankRequest;

  elements.content.innerHTML = loadingMarkup("正在读取题库事实与策展视图...");
  document.title = `算法题库 · ${state.manifest.title}`;

  try {
    await loadFactBank();
    if (requestId !== state.factBankRequest || !state.bankActive) {
      return;
    }
    const selected = Number.isInteger(selectedId) && selectedId > 0
      ? state.factBank.recordById[String(selectedId)] || null
      : null;
    state.bankDetailActive = Boolean(selected);
    document.body.classList.toggle(
      "bank-stage-focus",
      state.bankDetailActive && (state.bankStage < 6 || state.bankMode === "blind")
    );
    let experiment = null;
    if (selected && state.bankView === "analysis" && state.bankStage === 6) {
      elements.content.innerHTML = loadingMarkup("正在读取候选比较与方向确认证据...");
      experiment = await loadAnalysisExperiment(selected.id);
      if (requestId !== state.factBankRequest || !state.bankActive) {
        return;
      }
    }
    elements.content.innerHTML = renderFactBankPage(selected, experiment);
    addCopyButtons(elements.content);
    elements.content.querySelectorAll("pre code").forEach((block) => {
      if (window.hljs) {
        window.hljs.highlightElement(block);
      }
    });
    document.title = selected
      ? `${selected.id}. ${selected.titleCn} · 算法题库`
      : `算法题库 · ${state.manifest.title}`;
    window.scrollTo({ top: 0, behavior: "auto" });
    refreshIcons();
  } catch (error) {
    if (requestId !== state.factBankRequest || !state.bankActive) {
      return;
    }
    elements.content.innerHTML = renderBankError(error);
    refreshIcons();
  }
}

async function loadFactBank() {
  if (state.factBank) {
    return state.factBank;
  }
  if (!state.factBankPromise) {
    const revision = encodeURIComponent(state.manifest.revision || "local");
    state.factBankPromise = fetch(`assets/fact-bank.json?v=${revision}`, { cache: "no-cache" })
      .then((response) => {
        if (!response.ok) {
          throw new Error(`官方题面事实读取失败：HTTP ${response.status}`);
        }
        return response.json();
      })
      .then((factBank) => {
        state.factBank = factBank;
        return factBank;
      })
      .catch((error) => {
        state.factBankPromise = null;
        throw error;
      });
  }
  return state.factBankPromise;
}

async function loadAnalysisExperiments() {
  if (state.analysisExperiments) {
    return state.analysisExperiments;
  }
  if (!state.analysisExperimentsPromise) {
    const revision = encodeURIComponent(state.manifest.revision || "local");
    state.analysisExperimentsPromise = fetch(
      `assets/analysis-experiments.json?v=${revision}`,
      { cache: "no-cache" }
    )
      .then((response) => {
        if (!response.ok) {
          throw new Error(`分析实验数据读取失败：HTTP ${response.status}`);
        }
        return response.json();
      })
      .then((experiments) => {
        state.analysisExperiments = experiments;
        return experiments;
      })
      .catch((error) => {
        state.analysisExperimentsPromise = null;
        throw error;
      });
  }
  return state.analysisExperimentsPromise;
}

async function loadAnalysisExperiment(problemId) {
  const experiments = await loadAnalysisExperiments();
  return experiments.problemById?.[String(problemId)] || null;
}

function normalizeBankView(value) {
  return ["official", "analysis", "interview", "system", "tags"].includes(value)
    ? value
    : "official";
}

function normalizeBankDifficulty(value) {
  return ["Easy", "Medium", "Hard"].includes(value) ? value : "all";
}

function normalizeBankMode(value) {
  return value === "blind" ? "blind" : "read";
}

function normalizeBankStage(value) {
  const stage = Number.parseInt(value, 10);
  return Number.isInteger(stage) && stage >= 1 && stage <= BANK_STAGES.length
    ? stage
    : 1;
}

function normalizeBankHandoff(value) {
  const handoff = Number.parseInt(value, 10);
  return [3, 4, 5].includes(handoff) ? handoff : 3;
}

function bankHref({
  view = state.bankView,
  group = "all",
  q = "",
  difficulty = "all",
  id = null,
  stage = 1,
  handoff = state.bankHandoff,
  mode = "read",
  attempt = "",
} = {}) {
  const params = new URLSearchParams();
  const normalizedView = normalizeBankView(view);
  const normalizedStage = normalizeBankStage(stage);
  params.set("view", normalizedView);
  if (group && group !== "all") {
    params.set("group", group);
  }
  if (q) {
    params.set("q", q);
  }
  if (difficulty && difficulty !== "all") {
    params.set("difficulty", difficulty);
  }
  if (id !== null && id !== undefined && id !== "") {
    params.set("id", String(id));
    params.set("stage", String(normalizedStage));
    if (normalizedStage === 3) {
      params.set("handoff", String(normalizeBankHandoff(handoff)));
    }
  }
  if (normalizedView === "analysis" && normalizeBankMode(mode) === "blind") {
    params.set("mode", "blind");
    if (attempt === "new") {
      params.set("attempt", "new");
    }
  }
  return `#/bank?${params.toString()}`;
}

function renderFactBankPage(selectedRecord, experiment = null) {
  const factBank = state.factBank;
  const stats = factBank.stats;
  const views = factBank.views;
  const currentView = views[state.bankView];
  const intro = bankPageIntro(state.bankView);
  return `
    <section class="fact-bank">
      <header class="bank-hero">
        <p class="review-eyebrow"><i data-lucide="library-big"></i>${escapeHtml(intro.eyebrow)}</p>
        <h1>${escapeHtml(intro.title)}</h1>
        <p>
          ${escapeHtml(intro.body)}
        </p>
        <p class="bank-evidence-boundary">
          官方题面快照、本地策展和人工推导现在是三种不同证据。
          当前题库快照中，本人闭卷验证 ${stats.closedBookVerified || 0} 道，运行验证 ${stats.runtimeVerified || 0} 道；页面内新登记的自述只保存在这台电脑的浏览器里。
          其余题目不能据此声称“已经理解”或“已经记住”。
        </p>
        <div class="bank-stat-line">
          <span><strong>${stats.records}</strong> 道原题事实</span>
          <span><strong>${stats.easy}</strong> 简单</span>
          <span><strong>${stats.medium}</strong> 中等</span>
          <span><strong>${stats.hard}</strong> 困难</span>
          <span><strong>${stats.complexityNotSpecified}</strong> 道未规定复杂度</span>
          <span><strong>${stats.closedBookVerified || 0}</strong> 道本人闭卷通过</span>
          <span><strong>${stats.runtimeVerified || 0}</strong> 道运行验证通过</span>
          <span><strong>${stats.hot100Covered}/${stats.hot100Total}</strong> 本地 Hot 100 已入事实库</span>
          <span><strong>${stats.systemFormUnmapped}</strong> 道未显式归入体系形态</span>
        </div>
      </header>

      <nav class="bank-view-switch" aria-label="题面事实视图">
        ${Object.entries(views)
          .map(
            ([id, view]) => `
              <a class="bank-view-tab ${id === state.bankView ? "active" : ""}" href="${bankHref({ view: id, mode: "read" })}">
                <span>${escapeHtml(view.label)}</span>
                <small>${escapeHtml(bankViewMeta(id))}</small>
              </a>
            `
          )
          .join("")}
      </nav>

      <section class="bank-view-note" aria-label="当前视图说明">
        <span>${escapeHtml(currentView.label)}</span>
        <p>${escapeHtml(currentView.description)}</p>
      </section>

      ${state.bankView === "analysis" && !selectedRecord ? renderLocalEvidenceOverview() : ""}

      ${selectedRecord ? renderSelectedBankDetail(selectedRecord, state.bankStage, experiment) : renderBankBrowser()}
    </section>
  `;
}

function renderLocalEvidenceOverview() {
  const evidence = summarizeLocalEvidence();
  const breakpointRows = [1, 2, 3, 4, 5, 6, 7].map((stage) => ({
    stage,
    count: evidence.breakpointCounts.get(stage) || 0,
  }));
  const noBreakpoint = evidence.breakpointCounts.get(0) || 0;
  const maxCount = Math.max(1, ...breakpointRows.map((item) => item.count), noBreakpoint);
  const recent = evidence.records
    .filter((item) => Boolean(sealedClosedBookAttempt(item.record)))
    .sort(
      (left, right) =>
        new Date(right.record.closedBook?.recordedAt || 0) -
        new Date(left.record.closedBook?.recordedAt || 0)
    )
    .slice(0, 5);
  return `
    <section class="bank-local-evidence" aria-label="本机学习证据摘要">
      <header class="bank-local-evidence-head">
        <div>
          <span>LOCAL EVIDENCE · ONLY THIS BROWSER</span>
          <h2>先看真实留下的证据，不看生成数量</h2>
        </div>
        <div class="bank-local-evidence-actions">
          <button class="secondary-button compact" type="button" data-bank-evidence-export>
            <i data-lucide="download"></i>导出本机记录
          </button>
          <label class="secondary-button compact bank-evidence-import-label">
            <i data-lucide="upload"></i>恢复备份
            <input type="file" accept="application/json,.json" data-bank-evidence-import hidden />
          </label>
        </div>
      </header>
      <p class="bank-local-evidence-boundary">
        阶段草稿和闭卷登记都来自本机自述，不是系统判分，也不写回题库快照。导出的文件用于备份或带到其他设备；恢复备份会整体替换本机记录，并先请求确认。
      </p>
      ${renderBankEvidenceNotice()}
      <div class="bank-local-evidence-stats">
        <span><strong>${evidence.withDrafts}</strong><small>道题留有阶段草稿</small></span>
        <span><strong>${evidence.sealedClosedBookCount}</strong><small>道题留有密封盲测</small></span>
        <span><strong>${evidence.dueRecallCount}</strong><small>次延迟回访已到期</small></span>
        <span><strong>${evidence.recallCount}</strong><small>次延迟复述已登记</small></span>
      </div>
      <div class="bank-local-evidence-grid">
        <div class="bank-breakpoint-panel">
          <div class="bank-local-evidence-subhead">
            <h3>最早断点分布</h3>
            <span>${evidence.sealedClosedBookCount ? "只按密封盲测统计" : evidence.closedBookCount ? "历史自述不进入断点统计" : "还没有密封记录"}</span>
          </div>
          <div class="bank-breakpoint-list">
            ${breakpointRows
              .map(
                ({ stage, count }) => `
                  <div class="bank-breakpoint-row">
                    <span>阶段 ${stage} · ${escapeHtml(BANK_STAGES[stage - 1].label)}</span>
                    <i style="--breakpoint-width: ${Math.max(0, (count / maxCount) * 100).toFixed(2)}%"></i>
                    <strong>${count}</strong>
                  </div>
                `
              )
              .join("")}
            <div class="bank-breakpoint-row bank-breakpoint-zero">
              <span>密封无空白 · 不等于推导正确</span>
              <i style="--breakpoint-width: ${Math.max(0, (noBreakpoint / maxCount) * 100).toFixed(2)}%"></i>
              <strong>${noBreakpoint}</strong>
            </div>
          </div>
        </div>
        <div class="bank-recent-evidence">
          <div class="bank-local-evidence-subhead">
            <h3>最近登记</h3>
            <span>${recent.length ? "从最近一次断点继续" : "完成一次闭卷后再看"}</span>
          </div>
          ${
            recent.length
              ? `<ol class="bank-recent-evidence-list">${recent
                  .map(({ id, record }) => {
                    const problem = state.factBank.recordById[String(id)];
                    const sealedAttempt = sealedClosedBookAttempt(record);
                    const comparison = blindComparisonForAttempt(record, sealedAttempt);
                    const comparisonComplete = blindComparisonIsComplete(
                      comparison,
                      sealedAttempt
                    );
                    const blankBreakpoint = Number.parseInt(sealedAttempt?.breakpoint, 10);
                    const checkedBreakpoint = Number.parseInt(
                      comparisonComplete ? comparison.correctnessBreakpoint : "",
                      10
                    );
                    const breakpoint = Number.isInteger(checkedBreakpoint)
                      ? checkedBreakpoint
                      : blankBreakpoint;
                    const stage = breakpoint > 0 ? breakpoint : 7;
                    const recallSchedule = bankRecallSchedule(record);
                    const recalls = sealedAttempt && Array.isArray(record.recalls)
                      ? record.recalls.filter(
                          (recall) =>
                            recall?.attemptId === sealedAttempt.id &&
                            recall.recallSchemaVersion === BANK_RECALL_SCHEMA_VERSION
                        )
                      : [];
                    const breakpointLabel = !sealedAttempt
                      ? "历史自述，未通过独立盲测"
                      : !comparison
                        ? blankBreakpoint === 0
                          ? "密封试写九栏均非空；尚未核对正确性"
                          : `密封最早空白在阶段 ${blankBreakpoint}；尚未核对正确性`
                        : !comparisonComplete
                          ? comparison.schemaVersion === BLIND_COMPARISON_SCHEMA_VERSION
                            ? "核对不完整；不能开放延迟回访"
                            : "旧版核对缺少逐项依据；不能开放延迟回访"
                        : breakpoint === 0
                          ? "逐项核对与最小输入均未发现不一致；仍需延迟回访"
                          : Number.isInteger(breakpoint)
                            ? `核对后最早不一致在阶段 ${breakpoint} · ${BANK_STAGES[breakpoint - 1]?.label || "未记录"}`
                            : "核对断点未记录";
                    return `
                      <li>
                        <a href="${bankHref({
                          view: "analysis",
                          group: "all",
                          id,
                          stage,
                        })}">
                          <span>${problem ? `${escapeHtml(problem.id)} · ${escapeHtml(problem.titleCn)}` : `题目 ${escapeHtml(id)}`}</span>
                          <strong>${escapeHtml(breakpointLabel)} · 已复述 ${recalls.length} 次${recallSchedule?.isDue ? " · 已到期" : ""}</strong>
                          <small>${escapeHtml(formatLocalEvidenceTime(record.closedBook?.recordedAt))}</small>
                          <i data-lucide="arrow-up-right"></i>
                        </a>
                      </li>
                    `;
                  })
                  .join("")}</ol>`
              : `<div class="bank-local-evidence-empty">
                  <strong>没有本人闭卷记录</strong>
                  <p>这里为空是有效信息：当前没有任何记录能支持“标准有效”或“题目已掌握”的说法。</p>
                  <a href="${bankHref({ view: "analysis", group: "all", id: 11, stage: 1 })}">从题目 11 开始记录<i data-lucide="arrow-right"></i></a>
                </div>`
          }
        </div>
      </div>
    </section>
  `;
}

function summarizeLocalEvidence() {
  const store = readBankEvidenceStore();
  const records = Object.entries(store)
    .map(([id, record]) => ({ id, record }))
    .filter(({ record }) => record && typeof record === "object");
  const breakpointCounts = new Map();
  let withDrafts = 0;
  let closedBookCount = 0;
  let sealedClosedBookCount = 0;
  let dueRecallCount = 0;
  let recallCount = 0;
  for (const { record } of records) {
    const stages = record.stages && typeof record.stages === "object" ? record.stages : {};
    if (Object.values(stages).some((entry) => String(entry?.text || "").trim())) {
      withDrafts += 1;
    }
    const sealedAttempt = sealedClosedBookAttempt(record);
    if (sealedAttempt) {
      closedBookCount += 1;
      sealedClosedBookCount += 1;
      const breakpoint = Number.parseInt(sealedAttempt.breakpoint, 10);
      if (Number.isInteger(breakpoint)) {
        breakpointCounts.set(breakpoint, (breakpointCounts.get(breakpoint) || 0) + 1);
      }
      const comparison = blindComparisonForAttempt(record, sealedAttempt);
      if (!blindComparisonIsComplete(comparison, sealedAttempt)) {
        continue;
      }
      const recalls = (Array.isArray(record.recalls) ? record.recalls : []).filter(
        (recall) =>
          recall?.attemptId === sealedAttempt.id &&
          recall.recallSchemaVersion === BANK_RECALL_SCHEMA_VERSION
      );
      recallCount += recalls.length;
      if (bankRecallSchedule(record)?.isDue) {
        dueRecallCount += 1;
      }
    }
  }
  return {
    records,
    withDrafts,
    closedBookCount,
    sealedClosedBookCount,
    dueRecallCount,
    recallCount,
    breakpointCounts,
  };
}

function bankPageIntro(view) {
  return {
    official: {
      eyebrow: "LeetCode 原题快照",
      title: "先确认题目到底写了什么",
      body: "这一页只展示题面、示例、约束、复杂度原文状态、官方标签和签名。数据范围不提前替你宣布算法，官方提示默认折叠，本地推导不混进原题事实。",
    },
    analysis: {
      eyebrow: "人工推导现场",
      title: "按人的顺序，把每一步为什么出现走清楚",
      body: "先读题并扩写，再辨对象、走慢过程、捕捉第一次变化；读过范围后才做第二次变化，最后比较候选并确认算法。这里没有“标题齐全就等于掌握”的捷径。",
    },
    interview: {
      eyebrow: "本地 Hot 100 策展",
      title: "按面试复习章节定位题目",
      body: "章节和 P0/P1/P2 来自仓库本地题单，不是 LeetCode 官方评级。打开题目后可查看官方事实、策展信息和独立的人工推导入口。",
    },
    system: {
      eyebrow: "计算机体系形态",
      title: "按问题在计算过程中承担的角色找题",
      body: "主体形态互斥，关联形态允许多归属。分类是本地建模工具，不是题目的唯一正确答案，也不替代从题面走到方向确认的过程。",
    },
    tags: {
      eyebrow: "LeetCode 官方标签",
      title: "按平台标签检索，但不让标签替你选算法",
      body: "标签是题目属性，不是解题顺序。点击题目后先看原题事实；推导要从对象、过程和数据范围重新长出来。",
    },
  }[view];
}

function bankViewMeta(view) {
  return {
    official: "Platform snapshot",
    analysis: "Human-first reasoning",
    interview: "Local Hot 100",
    system: "Explicit local mapping",
    tags: "LeetCode tags",
  }[view] || "";
}

function renderHot100Coverage(view) {
  const groups = Array.isArray(view.groups) ? view.groups : [];
  return `
    <section class="bank-hot100-coverage" aria-label="本地 Hot 100 覆盖情况">
      <div class="bank-hot100-coverage-head">
        <div>
          <span>LOCAL CURATION · ${escapeHtml(view.checkedAt || "日期未记录")}</span>
          <strong>${view.coveredCount}/${view.totalIds} 道已有官方题面事实</strong>
        </div>
        <p>${escapeHtml(view.sourcePath || "来源未记录")}。缺失题号保留在这里，避免把“事实库 66 道”误说成“Hot 100 已整理完”。</p>
      </div>
      <div class="bank-hot100-chapter-list">
        ${groups
          .map(
            (group) => `
              <div>
                <span>${escapeHtml(group.label)}</span>
                <strong>${group.problemIds.length}/${group.problemIds.length + (group.missingProblemIds?.length || 0)}</strong>
                ${
                  group.missingProblemIds?.length
                    ? `<small>缺 ${group.missingProblemIds.map((id) => escapeHtml(String(id))).join("、")}</small>`
                    : `<small>已覆盖全章</small>`
                }
              </div>
            `
          )
          .join("")}
      </div>
    </section>
  `;
}

function renderBankBrowser() {
  const view = state.factBank.views[state.bankView];
  if (state.bankGroup !== "all" && !view.groups.some((group) => group.id === state.bankGroup)) {
    state.bankGroup = "all";
  }
  const groups = view.groups || [];
  return `
    <section class="bank-browser" id="bank-browser">
      ${state.bankView === "interview" ? renderHot100Coverage(view) : ""}
      <div class="bank-toolbar">
        <label class="bank-search-control">
          <span>${state.bankView === "official" ? "搜索题号、题目名或原题词句" : "搜索题号、题目名或当前视图要素"}</span>
          <i data-lucide="search"></i>
          <input id="bank-query" type="search" value="${escapeAttribute(state.bankQuery)}" placeholder="${state.bankView === "official" ? "例如：两数之和、target =、1-Two-Sum" : "例如：Hot 100、P0、动态规划、数组"}">
        </label>
        <label>
          <span>当前视图分组</span>
          <select id="bank-group-filter">
            <option value="all" ${state.bankGroup === "all" ? "selected" : ""}>全部（${state.factBank.stats.records}）</option>
            ${groups
              .map(
                (group) => {
                  const total = Number(group.problemIds?.length || 0);
                  const missing = Number(group.missingProblemIds?.length || 0);
                  const primaryCount = Number(group.primaryProblemIds?.length || 0);
                  const relatedCount = Number(group.relatedProblemIds?.length || 0);
                  const countLabel =
                    primaryCount || relatedCount
                      ? `${total} · 主体 ${primaryCount} / 关联 ${relatedCount}`
                      : `${total}${missing ? `/${total + missing}` : ""}`;
                  return `
                    <option value="${escapeAttribute(group.id)}" ${group.id === state.bankGroup ? "selected" : ""}>
                      ${escapeHtml(group.label)}（${countLabel}）
                    </option>
                  `;
                }
              )
              .join("")}
          </select>
        </label>
        <label>
          <span>LeetCode 难度</span>
          <select id="bank-difficulty-filter">
            ${renderBankOption("all", "全部难度", state.bankDifficulty)}
            ${renderBankOption("Easy", "简单", state.bankDifficulty)}
            ${renderBankOption("Medium", "中等", state.bankDifficulty)}
            ${renderBankOption("Hard", "困难", state.bankDifficulty)}
          </select>
        </label>
      </div>
      <div id="bank-results" aria-live="polite">
        ${renderBankResults()}
      </div>
    </section>
  `;
}

function renderBankOption(value, label, selected) {
  return `<option value="${escapeAttribute(value)}" ${value === selected ? "selected" : ""}>${escapeHtml(label)}</option>`;
}

function renderBankResults() {
  const records = filteredBankRecords();
  const evidenceStore = readBankEvidenceStore();
  const view = state.factBank.views[state.bankView];
  const group = view.groups.find((item) => item.id === state.bankGroup);
  const context = group ? group.label : view.label;
  return `
    <div class="bank-results-meta">
      <span>${escapeHtml(context)}</span>
      <strong>${records.length} 道</strong>
      <small>列表只表示当前视图的分类位置；不表示已经理解、记住或通过闭卷复现。</small>
    </div>
    ${
      records.length
        ? `<div class="bank-problem-list">${records.map((record) => renderBankProblemRow(record, group, evidenceStore)).join("")}</div>`
        : `
          <div class="bank-empty">
            <i data-lucide="search-x"></i>
            <strong>当前条件下没有题目</strong>
            <p>换一个分组、难度或更短的关键词。筛选结果不是学习进度。</p>
          </div>
        `
    }
  `;
}

function filteredBankRecords() {
  const view = state.factBank.views[state.bankView];
  const group = view.groups.find((item) => item.id === state.bankGroup);
  const allowedIds = group ? new Set(group.problemIds.map(String)) : null;
  const query = normalizeText(state.bankQuery);
  const includeFacets = state.bankView !== "official";
  return state.factBank.records
    .filter((record) => !allowedIds || allowedIds.has(String(record.id)))
    .filter((record) => state.bankDifficulty === "all" || record.difficulty === state.bankDifficulty)
    .filter(
      (record) =>
        !query ||
        bankRecordSearchText(
          record,
          includeFacets,
          state.bankView === "system" ? systemFormRole(record, group) : ""
        ).includes(query)
    )
    .sort(
      (left, right) =>
        ["Easy", "Medium", "Hard"].indexOf(left.difficulty) -
          ["Easy", "Medium", "Hard"].indexOf(right.difficulty) ||
        left.id - right.id
    );
}

function bankRecordSearchText(record, includeFacets = false, systemRole = "") {
  const cacheKey = includeFacets
    ? `_searchTextWithFacets${systemRole ? `_${systemRole}` : ""}`
    : "_searchText";
  if (!record[cacheKey]) {
    const forms = record.systemForms || [];
    const facets = includeFacets
      ? [
          record.hot100?.chapterLabel,
          record.hot100?.priority,
          ...forms.map((form) => `${form.label} ${form.role}`),
          systemRole === "primary"
            ? "主体形态 主体 primary"
            : systemRole === "related"
              ? "关联形态 关联 related"
              : "主体形态 关联形态 primary related",
          record.humanChain?.label,
          record.reviewEntry?.label,
          ...(record.officialTags || []).map((tag) => tag.translatedName),
        ]
      : [];
    record[cacheKey] = normalizeText(
      [
        record.id,
        record.titleCn,
        record.titleEn,
        ...facets,
        stripHtmlText(record.descriptionHtml),
        ...(record.constraints || []),
      ].join(" ")
    );
  }
  return record[cacheKey];
}

function systemFormRole(record, group = null) {
  if (group?.primaryProblemIds?.map(String).includes(String(record.id))) {
    return "primary";
  }
  if (group?.relatedProblemIds?.map(String).includes(String(record.id))) {
    return "related";
  }
  if ((record.primarySystemForms || []).length) {
    return "primary";
  }
  if ((record.relatedSystemForms || []).length) {
    return "related";
  }
  return "";
}

function renderSystemFormChips(record, group = null) {
  const forms = record.systemForms || [];
  if (!forms.length) {
    return "";
  }
  const currentRole = group ? systemFormRole(record, group) : "";
  const primaryForms = forms.filter(
    (form) => form.role === "primary" || (!form.role && !currentRole)
  );
  const relatedForms = forms.filter(
    (form) => form.role === "related" || (!form.role && currentRole === "related")
  );
  const visible = [
    ...primaryForms.slice(0, 1).map((form) => ({ form, role: "primary" })),
    ...relatedForms.slice(0, 2).map((form) => ({ form, role: "related" })),
  ];
  const hiddenRelated = Math.max(0, relatedForms.length - 2);
  return `
    ${visible
      .map(
        ({ form, role }) => `
          <span class="bank-system-form bank-system-form-${role}">
            <b>${role === "primary" ? "主体" : "关联"}</b>${escapeHtml(form.label)}
          </span>
        `
      )
      .join("")}
    ${hiddenRelated ? `<span class="bank-system-form-more">+${hiddenRelated} 关联形态</span>` : ""}
  `;
}

function renderBankProblemRow(record, group = null, evidenceStore = readBankEvidenceStore()) {
  const showLocalPriority = state.bankView === "interview";
  const showOfficialTags = state.bankView === "tags";
  const showSystemForms = state.bankView === "system";
  const hot100 = record.hot100;
  return `
    <a class="bank-problem-row" href="${bankHref({
      view: state.bankView,
      group: state.bankGroup,
      q: state.bankQuery,
      difficulty: state.bankDifficulty,
      id: record.id,
    })}">
      <span class="bank-problem-number">${escapeHtml(String(record.id).padStart(2, "0"))}</span>
      <span class="bank-problem-main">
        <strong>${escapeHtml(record.titleCn)}</strong>
        <small>${escapeHtml(record.titleEn || "")}</small>
      </span>
      <span class="bank-problem-tags">
        <span class="bank-difficulty bank-difficulty-${escapeAttribute(record.difficulty)}">${escapeHtml(difficultyLabel(record.difficulty))}</span>
        ${
          state.bankView === "analysis"
            ? `<span class="bank-evidence-inline">${escapeHtml(localEvidenceStatusLabel(evidenceStore[String(record.id)]))}</span>`
            : ""
        }
        ${showSystemForms ? renderSystemFormChips(record, group) : ""}
        ${showLocalPriority && hot100 ? `<span>${escapeHtml(hot100.chapterLabel)}</span><span class="bank-priority">${escapeHtml(hot100.priority)}</span><span>本地题单</span>` : ""}
        ${showOfficialTags ? record.officialTags.slice(0, 2).map((tag) => `<span>${escapeHtml(tag.translatedName)}</span>`).join("") : ""}
      </span>
      <i data-lucide="arrow-up-right"></i>
    </a>
  `;
}

function localEvidenceStatusLabel(record) {
  const sealedAttempt = sealedClosedBookAttempt(record);
  if (sealedAttempt) {
    const comparison = blindComparisonForAttempt(record, sealedAttempt);
    if (!comparison) {
      return "盲测已密封，待核对";
    }
    if (!blindComparisonIsComplete(comparison, sealedAttempt)) {
      return comparison.schemaVersion === BLIND_COMPARISON_SCHEMA_VERSION
        ? "核对不完整，未开放回访"
        : "旧版核对，缺少逐项依据";
    }
    const recallSchedule = bankRecallSchedule(record);
    if (recallSchedule?.isDue) {
      return "本机回访已到期";
    }
    if (
      Array.isArray(record.recalls) &&
      record.recalls.some(
        (recall) =>
          recall?.attemptId === sealedAttempt.id &&
          recall.recallSchemaVersion === BANK_RECALL_SCHEMA_VERSION
      )
    ) {
      return "本机有延迟复述";
    }
    return "已核对，待延迟回访";
  }
  if (record?.closedBook?.status === "complete") {
    return "历史自述，未通过盲测";
  }
  if (
    record?.blindDraft?.answers &&
    typeof record.blindDraft.answers === "object" &&
    Object.values(record.blindDraft.answers).some((value) => String(value || "").trim())
  ) {
    return "本机有盲测草稿";
  }
  const stages = record?.stages && typeof record.stages === "object" ? record.stages : {};
  if (Object.values(stages).some((entry) => String(entry?.text || "").trim())) {
    return "本机有阶段草稿";
  }
  return "本机无学习记录";
}

function formatLocalEvidenceTime(value) {
  if (!value) {
    return "时间未记录";
  }
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) {
    return "时间未记录";
  }
  return date.toLocaleString("zh-CN", { hour12: false });
}

function evidenceLabel(value, prefix) {
  return {
    complete: `${prefix}已通过`,
    partial: `${prefix}部分完成`,
    failed: `${prefix}失败`,
    "not-tested": `${prefix}未测试`,
  }[value] || `${prefix}未测试`;
}

function renderSelectedBankDetail(record, stage, experiment = null) {
  if (state.bankView === "official") {
    return renderOfficialDetail(record);
  }
  if (state.bankView === "analysis") {
    if (state.bankMode === "blind") {
      return renderBlindDetail(record);
    }
    return renderBankDetail(record, stage, experiment);
  }
  return renderCurationDetail(record);
}

function renderOfficialDetail(record) {
  const complexity = record.complexity || {};
  const complexityLabels = {
    required: "LeetCode 题面有强制复杂度语句",
    "advanced-only": "只有 LeetCode 进阶文字提到复杂度",
    "not-specified": "LeetCode 原题未规定复杂度",
  };
  const sourceSha = record.sourceFactsSha256
    ? record.sourceFactsSha256.slice(0, 12)
    : "未记录";
  return `
    <section class="bank-detail bank-official-detail">
      <div class="bank-detail-top">
        <a class="secondary-button compact" href="${bankHref({
          view: state.bankView,
          group: state.bankGroup,
          q: state.bankQuery,
          difficulty: state.bankDifficulty,
        })}">
          <i data-lucide="arrow-left"></i>返回题目列表
        </a>
        <span>LeetCode 快照核验 ${escapeHtml(record.sourceCheckedAt || "未记录")}</span>
      </div>
      <header class="bank-detail-head">
        <p class="bank-detail-number">LeetCode ${escapeHtml(record.id)} · ${escapeHtml(difficultyLabel(record.difficulty))}</p>
        <h1>${escapeHtml(record.titleCn)}</h1>
        <p>${escapeHtml(record.titleEn || "")}</p>
        <div class="bank-chip-row bank-chain-status">
          <span class="bank-chain-status-item"><i data-lucide="database"></i>来源：LeetCode 平台快照</span>
          <span class="bank-chain-status-item"><i data-lucide="fingerprint"></i>事实摘要 ${escapeHtml(sourceSha)}</span>
        </div>
      </header>
      <div class="bank-official-layout">
        <main class="bank-official-main">
          <section class="bank-fact-section">
            <div class="bank-section-heading">
              <span>01</span>
              <div>
                <h2>原题题面</h2>
                <p>保留平台中文题面原文；图片、变量名和措辞均不在这里改写。</p>
              </div>
            </div>
            <div class="markdown-body bank-statement">${sanitizeHtml(record.descriptionHtml)}</div>
          </section>
          <section class="bank-fact-section">
            <div class="bank-section-heading">
              <span>02</span>
              <div>
                <h2>官方示例</h2>
                <p>示例用于核对输入输出，不替你完成过程扩写。</p>
              </div>
            </div>
            ${
              record.officialExamples?.length
                ? `<div class="bank-examples">${record.officialExamples
                    .map(
                      (example, index) => `
                        <div class="bank-example">
                          <span>示例 ${index + 1}</span>
                          <pre><code>输入：${escapeHtml(example.input || "")}\n输出：${escapeHtml(example.output || "")}${
                            example.explanation ? `\n解释：${escapeHtml(example.explanation)}` : ""
                          }</code></pre>
                        </div>
                      `
                    )
                    .join("")}</div>`
                : `<p class="bank-muted">LeetCode 快照中没有结构化示例。</p>`
            }
          </section>
          <section class="bank-fact-section">
            <div class="bank-section-heading">
              <span>03</span>
              <div>
                <h2>约束与数据范围</h2>
                <p>只抄平台明确写出的条件；这里是输入边界，不是算法结论。</p>
              </div>
            </div>
            ${
              record.constraints?.length
                ? `<ul class="bank-official-constraints">${record.constraints
                    .map((item) => `<li><code>${escapeHtml(item)}</code></li>`)
                    .join("")}</ul>`
                : `<p class="bank-muted">LeetCode 快照中没有单独列出约束。</p>`
            }
          </section>
          <section class="bank-fact-section">
            <div class="bank-section-heading">
              <span>04</span>
              <div>
                <h2>复杂度原文状态</h2>
                <p>这里只说明 LeetCode 题面有没有提出复杂度要求，不补充本地推导的复杂度。</p>
              </div>
            </div>
            <div class="bank-complexity-status bank-complexity-status-${escapeAttribute(complexity.status || "not-specified")}">
              <span>${escapeHtml(complexityLabels[complexity.status] || "复杂度状态未记录")}</span>
              ${
                complexity.required?.length
                  ? `<ul>${complexity.required.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`
                  : ""
              }
              ${
                complexity.advanced?.length
                  ? `<p>进阶文字：${complexity.advanced.map((item) => escapeHtml(item)).join("；")}</p>`
                  : ""
              }
            </div>
          </section>
        </main>
        <aside class="bank-detail-aside bank-official-aside">
          <section>
            <span class="bank-aside-label">官方标签</span>
            <div class="bank-chip-row">
              ${
                record.officialTags?.length
                  ? record.officialTags
                      .map((tag) => `<span>${escapeHtml(tag.translatedName || tag.name)}</span>`)
                      .join("")
                  : "<span>无标签</span>"
              }
            </div>
            <p>标签描述平台归类，不推出唯一解法。</p>
          </section>
          <section>
            <span class="bank-aside-label">来源</span>
            <a href="${escapeAttribute(record.sourceUrl || "#")}" target="_blank" rel="noreferrer">
              打开 LeetCode 原题<i data-lucide="external-link"></i>
            </a>
            <dl class="bank-source-facts">
              <div><dt>核验日期</dt><dd>${escapeHtml(record.sourceCheckedAt || "未记录")}</dd></div>
              <div><dt>事实摘要</dt><dd><code>${escapeHtml(sourceSha)}</code></dd></div>
            </dl>
          </section>
          <section>
            <span class="bank-aside-label">默认折叠</span>
            <details class="bank-official-hints">
              <summary>
                <span>
                  <strong>签名与 Java 模板</strong>
                  <small>模板只规定接口形态，不规定算法。</small>
                </span>
                <i data-lucide="chevron-down"></i>
              </summary>
              <div class="bank-code-body">
                <p>${escapeHtml(renderSignatureText(record.signature))}</p>
                <pre><code class="language-java">${escapeHtml(record.javaTemplate || "当前快照没有 Java 模板。")}</code></pre>
              </div>
            </details>
            <details class="bank-official-hints">
              <summary>
                <span>
                  <strong>LeetCode 官方提示</strong>
                  <small>${record.officialHints?.length || 0} 条；可能提前泄露方向。</small>
                </span>
                <i data-lucide="chevron-down"></i>
              </summary>
              <ol>
                ${
                  record.officialHints?.length
                    ? record.officialHints.map((hint) => `<li>${sanitizeHtml(hint)}</li>`).join("")
                    : "<li>当前快照没有官方提示。</li>"
                }
              </ol>
            </details>
          </section>
          <section>
            <span class="bank-aside-label">独立入口</span>
            <p>需要看本地推导时，进入人工推导视图；它不会回流污染这一页的官方事实。</p>
            <a class="primary-button compact" href="${bankHref({
              view: "analysis",
              group: "all",
              id: record.id,
              stage: 1,
            })}">进入人工推导<i data-lucide="arrow-right"></i></a>
          </section>
        </aside>
      </div>
    </section>
  `;
}

function renderCurationDetail(record) {
  const hot100 = record.hot100;
  const solution = record.solution;
  return `
    <section class="bank-detail">
      <div class="bank-detail-top">
        <a class="secondary-button compact" href="${bankHref({
          view: state.bankView,
          group: state.bankGroup,
          q: state.bankQuery,
          difficulty: state.bankDifficulty,
        })}">
          <i data-lucide="arrow-left"></i>返回题目列表
        </a>
        <span>${escapeHtml(state.factBank.views[state.bankView]?.label || "本地策展")}</span>
      </div>
      <header class="bank-detail-head">
        <p class="bank-detail-number">LeetCode ${escapeHtml(record.id)} · ${escapeHtml(difficultyLabel(record.difficulty))}</p>
        <h1>${escapeHtml(record.titleCn)}</h1>
        <p>${escapeHtml(record.titleEn || "")}</p>
        <div class="bank-chip-row">
          ${
            hot100
              ? `<span>${escapeHtml(hot100.chapterLabel)}</span><span class="bank-priority">${escapeHtml(hot100.priority)}</span><span>本地题单</span>`
              : ""
          }
          ${renderSystemFormChips(record)}
          ${(record.officialTags || []).map((tag) => `<span>${escapeHtml(tag.translatedName)}</span>`).join("")}
        </div>
      </header>
      <div class="bank-detail-layout">
        <main class="bank-detail-main">
          <section class="bank-fact-section">
            <div class="bank-section-heading">
              <span>原</span>
              <div>
                <h2>先保留官方题面</h2>
                <p>策展信息只负责定位，不改变题目事实。</p>
              </div>
            </div>
            <div class="markdown-body bank-statement">${sanitizeHtml(record.descriptionHtml)}</div>
          </section>
          <nav class="bank-reading-links">
            <a href="${bankHref({ view: "official", id: record.id, stage: 1 })}"><i data-lucide="database"></i>只看官方事实</a>
            <a href="${bankHref({ view: "analysis", group: "all", id: record.id, stage: 1 })}"><i data-lucide="git-branch"></i>进入人工推导</a>
            ${
              solution?.path
                ? `<a href="${docHref(solution.path, solution.reasoningAnchor)}"><i data-lucide="file-search"></i>本地题解文档</a>`
                : ""
            }
          </nav>
        </main>
        <aside class="bank-detail-aside">
          <section>
            <span class="bank-aside-label">本地策展边界</span>
            <p>Hot 100 章节、优先级和体系形态来自仓库人工归档，不是 LeetCode 官方评级。</p>
          </section>
          <section>
            <span class="bank-aside-label">体系形态</span>
            <div class="bank-chip-row">${renderSystemFormChips(record) || "<span>未分类</span>"}</div>
          </section>
          <section>
            <span class="bank-aside-label">证据状态</span>
            <p>${escapeHtml(evidenceLabel(record.evidence?.userClosedBook, "本人闭卷"))}；${escapeHtml(evidenceLabel(record.evidence?.verifiedRuntime, "运行验证"))}。</p>
          </section>
        </aside>
      </div>
    </section>
  `;
}

function bankStageForHandoff(handoff) {
  return {
    1: 1,
    2: 2,
    3: 3,
    4: 3,
    5: 3,
    6: 4,
    7: 5,
    8: 6,
    9: 7,
  }[handoff] || 1;
}

function latestBlindAttempt(stored) {
  const attempts = Array.isArray(stored?.blindAttempts) ? stored.blindAttempts : [];
  return attempts.length ? attempts[attempts.length - 1] : null;
}

function sealedClosedBookAttempt(stored) {
  const closedBook = stored?.closedBook;
  if (closedBook?.evidenceSource !== "sealed-blind-attempt" || !closedBook.attemptId) {
    return null;
  }
  const attempts = Array.isArray(stored.blindAttempts) ? stored.blindAttempts : [];
  return attempts.find(
    (attempt) =>
      attempt?.id === closedBook.attemptId &&
      attempt.mode === "blind" &&
      attempt.sealedBeforeReference === true
  ) || null;
}

function blindComparisonForAttempt(stored, attempt) {
  if (!attempt?.id) {
    return null;
  }
  const comparisons = Array.isArray(stored?.blindComparisons) ? stored.blindComparisons : [];
  return comparisons.find((comparison) => comparison?.attemptId === attempt.id) || null;
}

function hasComparisonText(value, minimumLength = MIN_COMPARISON_TEXT_LENGTH) {
  return String(value || "").trim().length >= minimumLength;
}

function comparisonCorrectionIsSpecific(value) {
  const text = String(value || "").trim();
  if (/^(未发现差异|没有发现差异|无差异)[。.!！]?$/.test(text)) {
    return true;
  }
  return hasComparisonText(text) && !/^(无|没有|不知道|未核对)[。.!！]?$/.test(text);
}

function blindComparisonIsComplete(comparison, attempt = null) {
  if (!comparison || comparison.schemaVersion !== BLIND_COMPARISON_SCHEMA_VERSION) {
    return false;
  }
  const verdicts = comparison.verdicts || {};
  const handoffEvidence = comparison.handoffEvidence || {};
  const answers = attempt?.answers || {};
  const handoffsComplete = HANDOFFS.every((_, index) => {
    const handoff = String(index + 1);
    const verdict = verdicts[handoff];
    if (!["match", "partial", "mismatch"].includes(verdict)) {
      return false;
    }
    if (!hasComparisonText(handoffEvidence[handoff])) {
      return false;
    }
    if (!String(answers[handoff] || "").trim() && verdict !== "mismatch") {
      return false;
    }
    return true;
  });
  const probe = comparison.probe || {};
  const probeComplete =
    ["hand-calculation", "code-run"].includes(probe.method) &&
    hasComparisonText(probe.input, 2) &&
    hasComparisonText(probe.expected, 1) &&
    hasComparisonText(probe.observed, 1) &&
    ["match", "mismatch"].includes(probe.agreement);
  if (
    !handoffsComplete ||
    !probeComplete ||
    !comparisonCorrectionIsSpecific(comparison.correction)
  ) {
    return false;
  }
  const hasMismatch = HANDOFFS.some(
    (_, index) => verdicts[String(index + 1)] !== "match"
  );
  return hasMismatch || probe.agreement === "match";
}

function blindComparisonDraftForAttempt(stored, attempt) {
  if (!attempt?.id) {
    return {};
  }
  const drafts = stored?.blindComparisonDrafts;
  const draft = drafts?.[attempt.id];
  return draft && typeof draft === "object" ? draft : {};
}

function renderBlindDetail(record) {
  const stored = readBankEvidence(record.id);
  const latest = sealedClosedBookAttempt(stored) || latestBlindAttempt(stored);
  const chainComplete = record.humanChain?.status === "complete";
  const showForm = chainComplete && (!latest || state.bankBlindAttemptNew);
  return `
    <section class="bank-detail blind-detail" data-bank-mode="blind" data-blind-problem-id="${escapeAttribute(record.id)}">
      <div class="bank-detail-top">
        <a class="secondary-button compact" href="${bankHref({
          view: "analysis",
          group: state.bankGroup,
          q: state.bankQuery,
          difficulty: state.bankDifficulty,
          id: record.id,
          stage: 1,
          mode: "read",
        })}">
          <i data-lucide="arrow-left"></i>退出盲测并查看参考
        </a>
        <span>BLIND INTERFACE · 本机自述 · 不自动判分</span>
      </div>
      <header class="bank-detail-head blind-detail-head">
        <p class="bank-detail-number">LeetCode ${escapeHtml(record.id)} · ${escapeHtml(difficultyLabel(record.difficulty))}</p>
        <h1>${escapeHtml(record.titleCn)}</h1>
        <p>${escapeHtml(record.titleEn || "")}</p>
        <div class="blind-boundary">
          <i data-lucide="shield"></i>
          <div>
            <strong>提交前不渲染作者推导、结论、代码和平台提示</strong>
            <p>这个界面只能证明页面在你密封前隐藏了什么，不能证明你没有使用其他标签页、浏览器工具或纸面资料。最早断点只按空白栏计算，不从内容自动判断对错。</p>
          </div>
        </div>
      </header>
      ${renderBlindOfficialFacts(record)}
      ${
        !chainComplete
          ? `<section class="bank-solution-gate blind-unavailable">
              <strong>本题没有可用的完整九交接模板</strong>
              <p>当前本地文档只有旧式结论题解。这里不把结论题解冒充现场推导，也不提供“完成盲测”的假入口。你仍可回到官方事实页阅读原题。</p>
              <a class="secondary-button compact" href="${bankHref({
                view: "official",
                id: record.id,
                stage: 1,
                mode: "read",
              })}"><i data-lucide="database"></i>只看官方事实</a>
            </section>`
          : showForm
            ? renderBlindAttemptForm(record, stored)
            : renderBlindSealedState(record, stored, latest)
      }
    </section>
  `;
}

function renderBlindOfficialFacts(record) {
  return `
    <section class="bank-fact-section blind-fact-section">
      <div class="bank-section-heading">
        <span>00</span>
        <div>
          <h2>官方题面与示例</h2>
          <p>这里只保留作答所必需的 LeetCode 原文和示例。数据范围放在交接 6；标签、官方提示、作者推导和代码在密封前都不出现。</p>
        </div>
      </div>
      <div class="markdown-body bank-statement">${sanitizeHtml(record.descriptionHtml)}</div>
      ${
        record.officialExamples?.length
          ? `<div class="bank-examples blind-examples">${record.officialExamples
              .map(
                (example, index) => `
                  <div class="bank-example">
                    <span>示例 ${index + 1}</span>
                    <pre><code>输入：${escapeHtml(example.input || "")}\n输出：${escapeHtml(example.output || "")}${
                      example.explanation ? `\n解释：${escapeHtml(example.explanation)}` : ""
                    }</code></pre>
                  </div>
                `
              )
              .join("")}</div>`
          : `<p class="bank-muted">当前快照没有结构化示例。</p>`
      }
    </section>
  `;
}

function renderBlindAttemptForm(record, stored) {
  const draft = stored.blindDraft?.answers && typeof stored.blindDraft.answers === "object"
    ? stored.blindDraft.answers
    : {};
  const previousCount = Array.isArray(stored.blindAttempts) ? stored.blindAttempts.length : 0;
  return `
    <section class="blind-attempt" data-bank-blind-attempt data-problem-id="${escapeAttribute(record.id)}">
      <header class="blind-attempt-head">
        <div>
          <span class="bank-aside-label">SEALED ATTEMPT · 独立试写</span>
          <h2>${previousCount ? `第 ${previousCount + 1} 轮盲测` : "先按人的顺序走完，再允许自己看参考"}</h2>
        </div>
        <span>${previousCount ? `已保留 ${previousCount} 次密封记录` : "尚未密封"}</span>
      </header>
      <p class="blind-attempt-note">
        九栏不是提交前的提示清单。每次只回答当时已经能回答的内容；写不出来就让这一栏保持空白。点击密封后，九栏会作为不可编辑快照保存，最早空白处会被记为本次断点。
      </p>
      <ol class="blind-handoff-list">
        ${HANDOFFS.map((handoff, index) =>
          renderBlindHandoffField(record, handoff, index + 1, draft)
        ).join("")}
      </ol>
      <label class="blind-attestation">
        <input type="checkbox" data-bank-blind-attest />
        <span>我确认：密封前没有打开作者推导、题解、代码、官方提示或其他标签页；上面的内容是我此刻真实写出的，空白也保留为空白。</span>
      </label>
      <div class="blind-seal-actions">
        <button class="primary-button compact" type="button" data-bank-blind-seal>
          <i data-lucide="lock-keyhole"></i>密封九栏并揭示参考入口
        </button>
        <span data-bank-blind-feedback>密封后不能修改这次记录；仍可开始新一轮盲测。</span>
      </div>
    </section>
  `;
}

function renderBlindHandoffField(record, handoff, handoffNumber, draft) {
  const value = draft[String(handoffNumber)] || "";
  const showConstraints = handoffNumber === 6;
  return `
    <li class="blind-handoff-item" data-bank-blind-handoff="${handoffNumber}">
      <header>
        <span>交接 ${handoffNumber}</span>
        <div>
          <small>${escapeHtml(handoff.stage)} · ${escapeHtml(handoff.stageTitle)}</small>
          <h3>${escapeHtml(handoff.title)}</h3>
        </div>
      </header>
      <p class="blind-handoff-question"><strong>此刻只能问：</strong>${escapeHtml(handoff.question)}</p>
      <p class="blind-handoff-evidence"><strong>完工后应留下：</strong>${escapeHtml(handoff.evidence)}</p>
      ${
        showConstraints
          ? `<div class="blind-constraint-reveal">
              <span>交接 6 现在才展开 LeetCode 数据范围</span>
              ${
                record.constraints?.length
                  ? `<ul>${record.constraints.map((item) => `<li><code>${escapeHtml(item)}</code></li>`).join("")}</ul>`
                  : "<p>当前快照没有单独列出约束。</p>"
              }
            </div>`
          : ""
      }
      <label>
        <span>我的纸面内容</span>
        <textarea
          data-bank-blind-answer
          data-handoff-index="${handoffNumber}"
          rows="${handoffNumber === 4 || handoffNumber === 9 ? 8 : 6}"
          placeholder="只写此刻真实能得到的内容；没有就留空。"
        >${escapeHtml(value)}</textarea>
      </label>
    </li>
  `;
}

function renderBlindSealedState(record, stored, attempt) {
  const attempts = Array.isArray(stored.blindAttempts) ? stored.blindAttempts : [];
  const comparison = blindComparisonForAttempt(stored, attempt);
  const comparisonDraft = blindComparisonDraftForAttempt(stored, attempt);
  const breakpoint = Number.parseInt(attempt.breakpoint, 10);
  const earliestHandoff = Number.parseInt(attempt.earliestBlankHandoff, 10);
  const breakpointLabel = breakpoint === 0
    ? "九栏均有文字；仅表示没有空白，不代表推导正确"
    : `阶段 ${breakpoint} · ${BANK_STAGES[breakpoint - 1]?.label || "未记录"}；交接 ${earliestHandoff} 最先空白`;
  return `
    <section class="blind-sealed" data-bank-blind-sealed>
      <header class="blind-sealed-head">
        <div>
          <span class="bank-aside-label">SEALED BEFORE REFERENCE</span>
          <h2>这次盲测已在查看作者参考前密封</h2>
          <p>${escapeHtml(formatLocalEvidenceTime(attempt.recordedAt))} · 本机第 ${attempts.length} 次记录</p>
        </div>
        <span class="blind-sealed-badge"><i data-lucide="lock"></i>不可编辑快照</span>
      </header>
      <div class="blind-sealed-breakpoint">
        <span>界面能算出的最早空白</span>
        <strong>${escapeHtml(breakpointLabel)}</strong>
        <p>空白位置是确定事实；答案是否正确仍需对照参考、逐交接核对并用输入验证。密封本身没有给这次推导判分，也不会自动开启延迟回访。</p>
      </div>
      <div class="blind-sealed-reveal">
        <div>
          <span class="bank-aside-label">REFERENCE NOW UNLOCKED</span>
          <h3>参考入口现在才出现</h3>
          <p>先保留你刚才的答案，再逐栏对照作者材料。不要直接覆盖原答案；下一轮盲测会创建新的密封记录。</p>
        </div>
        <div class="blind-sealed-actions">
          <a class="primary-button compact" href="${bankHref({
            view: "analysis",
            group: state.bankGroup,
            q: state.bankQuery,
            difficulty: state.bankDifficulty,
            id: record.id,
            stage: 1,
            mode: "read",
          })}"><i data-lucide="git-branch"></i>打开作者参考</a>
          <a class="secondary-button compact" href="${bankHref({
            view: "analysis",
            group: state.bankGroup,
            q: state.bankQuery,
            difficulty: state.bankDifficulty,
            id: record.id,
            stage: 1,
            mode: "blind",
            attempt: "new",
          })}"><i data-lucide="rotate-ccw"></i>开始新一轮盲测</a>
        </div>
      </div>
      <ol class="blind-sealed-answer-list">
        ${HANDOFFS.map((handoff, index) => {
          const answer = attempt.answers?.[String(index + 1)] || "";
          return `
            <li>
              <details>
                <summary>
                  <span>交接 ${index + 1} · ${escapeHtml(handoff.stageTitle)}</span>
                  <strong>${answer.trim() ? "已留下文字" : "空白 · 最早断点候选"}</strong>
                  <i data-lucide="chevron-down"></i>
                </summary>
                <p>${answer.trim() ? escapeHtml(answer) : "这一栏在密封时为空白。"}</p>
              </details>
            </li>
          `;
        }).join("")}
      </ol>
      ${renderBlindComparison(record, attempt, comparison, comparisonDraft)}
    </section>
  `;
}

function renderBlindComparison(record, attempt, comparison, draft) {
  const verdictLabels = {
    match: "与参考一致",
    partial: "部分一致",
    mismatch: "不一致或缺失",
  };
  const verdictOptions = [
    ["", "尚未核对"],
    ["match", verdictLabels.match],
    ["partial", verdictLabels.partial],
    ["mismatch", verdictLabels.mismatch],
  ];
  const verdicts = comparison?.verdicts || draft.verdicts || {};
  const handoffEvidence = comparison?.handoffEvidence || draft.handoffEvidence || {};
  const probe = comparison?.probe || draft.probe || {};
  const mismatches = HANDOFFS.map((_, index) => index + 1).filter(
    (handoff) => verdicts[String(handoff)] && verdicts[String(handoff)] !== "match"
  );
  const firstMismatch = mismatches[0] || 0;
  if (comparison) {
    const comparisonComplete = blindComparisonIsComplete(comparison, attempt);
    const currentSchema =
      comparison.schemaVersion === BLIND_COMPARISON_SCHEMA_VERSION;
    const stateLabel = comparisonComplete
      ? "完整核对已保存"
      : currentSchema
        ? "核对不完整，未开放回访"
        : "旧版核对，缺少逐项依据";
    const summary = comparisonComplete
      ? firstMismatch
        ? `最早不一致在交接 ${firstMismatch}，映射到阶段 ${bankStageForHandoff(firstMismatch)}。`
        : "九次交接都记为与参考一致，最小输入也与预期一致；这只表示本次核对未发现差异，不代表以后仍能独立回忆。"
      : "这条记录只保留当时写下的内容，不能作为延迟回访、连续成功或掌握证据。请开始新一轮密封盲测，再按当前字段完成核对。";
    return `
      <section class="blind-comparison ${comparisonComplete ? "is-checked" : "is-incomplete"}" data-bank-blind-comparison data-problem-id="${escapeAttribute(record.id)}" data-attempt-id="${escapeAttribute(attempt.id)}">
        <header>
          <div>
            <span class="bank-aside-label">REFERENCE CHECK RECORD</span>
            <h3>${comparisonComplete ? "这次核对通过了完整性门控" : "这次核对不能作为回访依据"}</h3>
          </div>
          <span class="blind-comparison-state">
            <i data-lucide="${comparisonComplete ? "file-check-2" : "circle-alert"}"></i>
            ${escapeHtml(stateLabel)}
          </span>
        </header>
        <p>
          核对时间 ${escapeHtml(formatLocalEvidenceTime(comparison.checkedAt))}。
          ${summary}
        </p>
        <div class="blind-comparison-verdicts">
          ${HANDOFFS.map((handoff, index) => {
            const handoffNumber = index + 1;
            const verdict = verdicts[String(handoffNumber)] || "";
            return `
              <span class="blind-comparison-verdict blind-comparison-${escapeAttribute(verdict || "unchecked")}">
                <b>交接 ${handoffNumber}</b>
                ${escapeHtml(verdictLabels[verdict] || "未记录")}
              </span>
            `;
          }).join("")}
        </div>
        <ol class="blind-comparison-evidence-list">
          ${HANDOFFS.map((handoff, index) => {
            const handoffNumber = index + 1;
            return `
              <li>
                <strong>交接 ${handoffNumber} · ${escapeHtml(handoff.stageTitle)}</strong>
                <p>${escapeHtml(
                  handoffEvidence[String(handoffNumber)] ||
                    "旧版记录没有保存这一项的对照依据。"
                )}</p>
              </li>
            `;
          }).join("")}
        </ol>
        <dl class="blind-comparison-record">
          <div>
            <dt>核对后补上的因果</dt>
            <dd>${escapeHtml(comparison.correction || "未记录")}</dd>
          </div>
          ${
            currentSchema
              ? `
                <div>
                  <dt>最小输入或边界</dt>
                  <dd>${escapeHtml(probe.input || "未记录")}</dd>
                </div>
                <div>
                  <dt>预期结果</dt>
                  <dd>${escapeHtml(probe.expected || "未记录")}</dd>
                </div>
                <div>
                  <dt>实际结果</dt>
                  <dd>${escapeHtml(probe.observed || "未记录")}</dd>
                </div>
                <div>
                  <dt>核对方式</dt>
                  <dd>${escapeHtml(
                    probe.method === "code-run" ? "运行实现" : probe.method === "hand-calculation" ? "手工演算" : "未记录"
                  )}</dd>
                </div>
                <div>
                  <dt>实际与预期</dt>
                  <dd>${escapeHtml(
                    probe.agreement === "match"
                      ? "一致"
                      : probe.agreement === "mismatch"
                        ? "不一致"
                        : "未记录"
                  )}</dd>
                </div>
              `
              : `
                <div>
                  <dt>旧版最小输入记录</dt>
                  <dd>${escapeHtml(comparison.counterexample || "未记录")}</dd>
                </div>
              `
          }
        </dl>
        <p class="blind-comparison-boundary">${escapeHtml(comparison.evidenceBoundary || "本机自述；未自动判分。")}</p>
      </section>
    `;
  }
  return `
    <section class="blind-comparison" data-bank-blind-comparison data-problem-id="${escapeAttribute(record.id)}" data-attempt-id="${escapeAttribute(attempt.id)}">
      <header>
        <div>
          <span class="bank-aside-label">REFERENCE CHECK · 不计为已经通过</span>
          <h3>看完参考后，逐交接核对原始快照</h3>
        </div>
        <span class="blind-comparison-state"><i data-lucide="scan-search"></i>等待核对</span>
      </header>
      <p>
        这一步不修改上面的原始答案。逐项判断当时写下的内容是否真的由题目事实推出；
        不能因为最终代码看起来对，就把前面的空栏或错误推导改记为“一致”。
      </p>
      <div class="blind-comparison-grid">
        ${HANDOFFS.map((handoff, index) => {
          const handoffNumber = index + 1;
          const selected = verdicts[String(handoffNumber)] || "";
          const evidence = handoffEvidence[String(handoffNumber)] || "";
          return `
            <label class="blind-comparison-handoff">
              <span>交接 ${handoffNumber} · ${escapeHtml(handoff.stageTitle)}</span>
              <select data-bank-comparison-verdict data-handoff-index="${handoffNumber}">
                ${verdictOptions
                  .map(
                    ([value, label]) =>
                      `<option value="${value}" ${selected === value ? "selected" : ""}>${escapeHtml(label)}</option>`
                  )
                  .join("")}
              </select>
              <textarea
                data-bank-comparison-evidence
                data-handoff-index="${handoffNumber}"
                rows="3"
                placeholder="写出原快照的哪句话与参考的哪一步对应，或具体缺了哪段因果。"
              >${escapeHtml(evidence)}</textarea>
            </label>
          `;
        }).join("")}
      </div>
      <div class="blind-comparison-probe">
        <label class="is-wide">
          <span>最小输入或边界</span>
          <textarea data-bank-comparison-probe="input" rows="2" placeholder="选一个能触发关键关系的最小输入，或只改变一个条件后的边界。">${escapeHtml(probe.input || "")}</textarea>
        </label>
        <label>
          <span>预期结果</span>
          <textarea data-bank-comparison-probe="expected" rows="2" placeholder="先写不看代码时预期的值、位置或停止时刻。">${escapeHtml(probe.expected || "")}</textarea>
        </label>
        <label>
          <span>实际结果</span>
          <textarea data-bank-comparison-probe="observed" rows="2" placeholder="写手工演算或运行当前实现后真正得到的结果。">${escapeHtml(probe.observed || "")}</textarea>
        </label>
        <label>
          <span>核对方式</span>
          <select data-bank-comparison-probe="method">
            <option value="" ${probe.method ? "" : "selected"}>请选择</option>
            <option value="hand-calculation" ${probe.method === "hand-calculation" ? "selected" : ""}>手工演算</option>
            <option value="code-run" ${probe.method === "code-run" ? "selected" : ""}>运行实现</option>
          </select>
        </label>
        <label>
          <span>实际与预期</span>
          <select data-bank-comparison-probe="agreement">
            <option value="" ${probe.agreement ? "" : "selected"}>请选择</option>
            <option value="match" ${probe.agreement === "match" ? "selected" : ""}>一致</option>
            <option value="mismatch" ${probe.agreement === "mismatch" ? "selected" : ""}>不一致</option>
          </select>
        </label>
      </div>
      <label class="blind-comparison-field">
        <span>核对后补上的最早因果</span>
        <textarea data-bank-comparison-correction rows="4" placeholder="只写原始快照里缺了什么，以及参考中的哪一步补上了它。没有差异就写“未发现差异”。">${escapeHtml(draft.correction || "")}</textarea>
      </label>
      <label class="blind-comparison-attest">
        <input type="checkbox" data-bank-comparison-attest />
        <span>我确认：逐交接写过对照依据，最小输入记录的是实际核对结果；上面的记录不会覆盖密封答案。</span>
      </label>
      <div class="blind-comparison-actions">
        <button class="primary-button compact" type="button" data-bank-comparison-save>
          <i data-lucide="file-check-2"></i>保存核对结果
        </button>
        <span data-bank-comparison-feedback>九项依据和最小输入均完整后才开放到期回访；记录仍是本机自述，不是系统判分。</span>
      </div>
    </section>
  `;
}

function renderBankDetail(record, stage, experiment = null) {
  const requestedStage = normalizeBankStage(stage);
  const availableStages = record.humanChain?.availableStages || [1];
  stage = availableStages.includes(requestedStage) ? requestedStage : 1;
  return `
    <section class="bank-detail" data-bank-stage="${stage}">
      <div class="bank-detail-top">
        <a class="secondary-button compact" href="${bankHref({
          view: state.bankView,
          group: state.bankGroup,
          q: state.bankQuery,
          difficulty: state.bankDifficulty,
        })}">
          <i data-lucide="arrow-left"></i>返回题目列表
        </a>
        <div class="bank-detail-top-actions">
          <span>REFERENCE MODE · 作者参考，不作为你的闭卷证据</span>
          ${
            record.humanChain?.status === "complete"
              ? `<a class="primary-button compact" href="${bankHref({
                  view: "analysis",
                  group: state.bankGroup,
                  q: state.bankQuery,
                  difficulty: state.bankDifficulty,
                  id: record.id,
                  stage: 1,
                  mode: "blind",
                })}"><i data-lucide="eye-off"></i>进入独立盲测</a>`
              : ""
          }
        </div>
      </div>
      ${renderBankDetailHeader(record, stage)}
      ${renderBankStageNavigation(record, stage)}
      <div class="bank-detail-layout">
        <div class="bank-detail-main">
          ${renderBankStageContent(record, stage, experiment)}
          ${renderBankEvidencePanel(record, stage)}
          ${renderBankStageGate(record, stage)}
        </div>
        ${renderBankDetailAside(record, stage)}
      </div>
    </section>
  `;
}

function renderBankEvidencePanel(record, stage) {
  const handoff = stage === 3 ? normalizeBankHandoff(state.bankHandoff) : null;
  const evidenceId = bankEvidenceId(record.id, stage, handoff);
  const stored = readBankEvidence(record.id);
  const entry = stored.stages?.[evidenceId] || {};
  const current = handoff ? HANDOFFS[handoff - 1] : BANK_STAGES[stage - 1];
  const savedAt = entry.savedAt
    ? new Date(entry.savedAt).toLocaleString("zh-CN", { hour12: false })
    : "";
  return `
    <section class="bank-evidence-entry" data-bank-evidence-entry data-problem-id="${escapeAttribute(record.id)}" data-stage="${stage}" data-handoff="${handoff || ""}">
      <div class="bank-evidence-head">
        <div>
          <span class="bank-aside-label">本机现场证据</span>
          <h3>${handoff ? `交接 ${handoff}` : `阶段 ${stage}`} 先留下刚才真实写出的内容</h3>
        </div>
        <span class="bank-evidence-save-state" data-bank-evidence-state>${savedAt ? `上次保存 ${escapeHtml(savedAt)}` : "尚未保存"}</span>
      </div>
      <p>只写你刚才实际写出的内容。没有推出来就直接记卡点，不要回头补一份“当时应该想到”的答案。内容只保存在这台电脑的浏览器里。</p>
      <label for="bank-evidence-${escapeAttribute(evidenceId)}">
        <strong>本次要留下的证据</strong>
        <span>${escapeHtml(current.evidence)}</span>
      </label>
      <textarea
        id="bank-evidence-${escapeAttribute(evidenceId)}"
        data-bank-evidence-textarea
        data-evidence-id="${escapeAttribute(evidenceId)}"
        rows="7"
        placeholder="写下当前阶段的对象、原句、过程、变化、预算、操作、方向或实现证据；写不出来时写下最早卡住的位置。"
      >${escapeHtml(entry.text || "")}</textarea>
      <div class="bank-evidence-actions">
        <button class="secondary-button compact" type="button" data-bank-evidence-save>
          <i data-lucide="save"></i>保存本阶段记录
        </button>
        <span>自动保存草稿；刷新后仍会保留。</span>
      </div>
      ${
        stage === 7
          ? `${renderBankClosedBookRecord(record, stored)}${renderBankRecallRecord(stored)}`
          : ""
      }
    </section>
  `;
}

function renderBankClosedBookRecord(record, stored) {
  const closedBook = stored.closedBook || {};
  const sealedAttempt = sealedClosedBookAttempt(stored);
  const comparison = blindComparisonForAttempt(stored, sealedAttempt);
  const comparisonComplete = blindComparisonIsComplete(comparison, sealedAttempt);
  const isRecorded = ["sealed", "checked", "complete"].includes(closedBook.status);
  const isSealed = Boolean(sealedAttempt);
  const isLegacy = isRecorded && !isSealed;
  const breakpoint = Number.parseInt(closedBook.breakpoint, 10);
  const recordedAt = closedBook.recordedAt
    ? new Date(closedBook.recordedAt).toLocaleString("zh-CN", { hour12: false })
    : "";
  const breakpointLabel = Number.isInteger(breakpoint)
    ? breakpoint === 0
      ? "九栏均有文字；不代表推导正确"
      : `阶段 ${breakpoint} · ${BANK_STAGES[breakpoint - 1]?.label || "未记录"}`
    : "最早断点未记录";
  const badgeLabel = isSealed
    ? comparisonComplete
      ? "已密封并完成逐项核对"
      : comparison
        ? "核对不完整，回访未开放"
      : "已密封，待逐交接核对"
    : isLegacy
      ? "历史自述，未通过独立盲测"
      : "尚无密封盲测记录";
  return `
    <div class="bank-closed-book-record">
      <div class="bank-closed-book-head">
        <div>
          <span class="bank-aside-label">闭卷证据门控</span>
          <h4>参考页不再接受一次勾选就登记 E2</h4>
        </div>
        <span class="bank-evidence-badge ${comparisonComplete ? "is-recorded" : ""}" data-bank-closed-book-state>
          ${escapeHtml(badgeLabel)}
        </span>
      </div>
      <p>
        闭卷记录必须先在独立盲测页完成九栏试写并密封。参考页无法证明刚才看过什么，因此这里只展示已有结果，
        不再提供手填断点或勾选登记的入口。密封仍只是本机自述，界面不能证明其他标签页、浏览器工具或纸面资料没有被使用。
      </p>
      ${
        isSealed
          ? `<div class="bank-recall-history">
              <span>密封于 ${escapeHtml(formatLocalEvidenceTime(sealedAttempt.recordedAt))}</span>
              <strong>${escapeHtml(
                comparisonComplete
                  ? Number.parseInt(comparison.correctnessBreakpoint, 10) === 0
                    ? "逐项核对未发现不一致，最小输入也与预期一致；仍需延迟回访"
                    : `逐项核对后最早不一致在阶段 ${comparison.correctnessBreakpoint}`
                  : comparison
                    ? "旧版或不完整核对只保留可读，不能开放延迟回访"
                  : breakpointLabel
              )}</strong>
            </div>`
          : isLegacy
            ? `<div class="bank-recall-locked">
                <i data-lucide="history"></i>
                <span>这是一条旧版自述记录${recordedAt ? `（${escapeHtml(recordedAt)}）` : ""}，保留可读，但不会被升级成密封盲测，也不开放延迟回访。</span>
              </div>`
            : `<div class="bank-recall-locked">
                <i data-lucide="lock"></i>
                <span>当前没有密封盲测。参考页上的“看懂了”不能替代一次封闭试写。</span>
              </div>`
      }
      <div class="bank-evidence-actions">
        <a class="primary-button compact" href="${bankHref({
          view: "analysis",
          group: state.bankGroup,
          q: state.bankQuery,
          difficulty: state.bankDifficulty,
          id: record.id,
          stage: 1,
          mode: "blind",
          attempt: isSealed ? "" : "new",
        })}">
          <i data-lucide="${isSealed ? "lock" : "eye-off"}"></i>${isSealed ? "查看已密封记录" : "进入独立盲测"}
        </a>
        <span>${isSealed ? `记录时间 ${escapeHtml(recordedAt || "未记录")}` : "密封后才能查看作者参考。"}</span>
      </div>
    </div>
  `;
}

function renderBankRecallRecord(stored) {
  const schedule = bankRecallSchedule(stored);
  const sealedAttempt = sealedClosedBookAttempt(stored);
  const comparison = blindComparisonForAttempt(stored, sealedAttempt);
  const comparisonComplete = blindComparisonIsComplete(comparison, sealedAttempt);
  const allRecalls = Array.isArray(stored.recalls) ? stored.recalls : [];
  const recalls = sealedAttempt
    ? allRecalls.filter(
        (recall) =>
          recall?.attemptId === sealedAttempt.id &&
          recall.recallSchemaVersion === BANK_RECALL_SCHEMA_VERSION
      )
    : [];
  const hasLegacyClosedBook =
    stored.closedBook?.status === "complete" && !sealedAttempt;
  const hasClosedBook = Boolean(sealedAttempt);
  const latest = recalls[recalls.length - 1];
  const dueLabel = hasLegacyClosedBook
    ? "历史自述不开放延迟回访"
    : !hasClosedBook
      ? "先完成一次独立盲测"
      : !comparison
        ? "先逐交接核对参考"
        : !comparisonComplete
          ? "旧版或不完整核对，回访未开放"
        : schedule?.isDue
          ? "现在可以延迟回访"
          : `${recalls.length ? `已登记 ${recalls.length} 次 · ` : ""}最早 ${formatLocalEvidenceTime(schedule?.dueAt)} 回访`;
  const lockedMessage = hasLegacyClosedBook
    ? "这条闭卷记录来自旧版自述，不会自动升级；请先在独立盲测页完成并密封一次九栏试写。"
    : !hasClosedBook
      ? "还没有密封盲测记录，暂不开放延迟回访登记。"
      : !comparison
        ? "这次盲测已经密封，但还没有逐交接对照参考。先记录一致、部分一致或不一致，再开放延迟回访。"
        : "这次核对缺少九项逐项依据或完整的最小输入结果，不能开放延迟回访。请开始新一轮盲测并按当前字段重做。";
  return `
    <div class="bank-recall-record">
      <div class="bank-closed-book-head">
        <div>
          <span class="bank-aside-label">延迟回忆与条件变化</span>
          <h4>隔一段时间，不看资料重新生成；再只改变一个最小条件</h4>
        </div>
        <span class="bank-evidence-badge ${schedule?.isDue || recalls.length ? "is-recorded" : ""}" data-bank-recall-state>
          ${escapeHtml(dueLabel)}
        </span>
      </div>
      <p>这一栏用来暴露遗忘和迁移缺口，不统计连续打卡。每次只改一个会影响答案位置、停止时刻、对象寿命或更新顺序的条件；说不清最早失效位置时，如实记录断点。</p>
      ${
        !hasClosedBook || !comparisonComplete
          ? `<div class="bank-recall-locked">
              <i data-lucide="lock"></i>
              <span>${escapeHtml(lockedMessage)}</span>
            </div>`
          : `
            <div class="bank-recall-history">
              <span>${latest ? `上次回访 ${escapeHtml(formatLocalEvidenceTime(latest.recordedAt))}` : `闭卷登记 ${escapeHtml(formatLocalEvidenceTime(stored.closedBook.recordedAt))}`}</span>
              <strong>${latest ? `第 ${recalls.length} 次 · 间隔 ${escapeHtml(String(latest.intervalDays || 1))} 天` : "等待第一次延迟回访"}</strong>
            </div>
            <div class="bank-recall-fields">
              <label for="bank-recall-condition-${escapeAttribute(stored.closedBook?.recordedAt || "new")}">
                <strong>这次只改变了哪个最小条件</strong>
                <textarea id="bank-recall-condition-${escapeAttribute(stored.closedBook?.recordedAt || "new")}" data-bank-recall-condition rows="4" placeholder="例如：某个相同值多出一个不同位置；停止时刻从“取到目标”改成“恰好越过目标”。"></textarea>
              </label>
              <label for="bank-recall-breakpoint-${escapeAttribute(stored.closedBook?.recordedAt || "new")}">
                <strong>条件改变后，最早从哪里失效</strong>
                <select id="bank-recall-breakpoint-${escapeAttribute(stored.closedBook?.recordedAt || "new")}" data-bank-recall-breakpoint>
                  <option value="">请选择</option>
                  ${[1, 2, 3, 4, 5, 6, 7]
                    .map(
                      (stage) =>
                        `<option value="${stage}">阶段 ${stage} · ${escapeHtml(BANK_STAGES[stage - 1].label)}</option>`
                    )
                    .join("")}
                  <option value="0">没有失效，条件变化后仍能重建</option>
                </select>
              </label>
            </div>
            <label class="bank-closed-book-attest bank-recall-attest">
              <input type="checkbox" data-bank-recall-attest />
              <span>这次回访确实发生在到期后，我隐藏了题解、代码和阶段笔记；先独立复述，再改变一个条件检查迁移。</span>
            </label>
            <div class="bank-evidence-actions">
              <button class="primary-button compact" type="button" data-bank-recall-save>
                <i data-lucide="history"></i>登记本次延迟复述
              </button>
              <span data-bank-recall-feedback>${schedule?.isDue ? "到期后仍可如实记录失败，失败不是欠账。" : "未到期前不能登记，避免把短时重读误当成长期记忆。"}</span>
            </div>
          `
      }
    </div>
  `;
}

function bankRecallSchedule(record) {
  const sealedAttempt = sealedClosedBookAttempt(record);
  if (!sealedAttempt) {
    return null;
  }
  const comparison = blindComparisonForAttempt(record, sealedAttempt);
  if (!blindComparisonIsComplete(comparison, sealedAttempt)) {
    return null;
  }
  const recalls = (Array.isArray(record.recalls) ? record.recalls : []).filter(
    (recall) =>
      recall?.attemptId === sealedAttempt.id &&
      recall.recallSchemaVersion === BANK_RECALL_SCHEMA_VERSION
  );
  const latest = recalls[recalls.length - 1];
  const baseValue = latest?.recordedAt || comparison.checkedAt || sealedAttempt.recordedAt;
  const baseTime = Date.parse(baseValue);
  if (!Number.isFinite(baseTime)) {
    return null;
  }
  let successStreak = 0;
  for (let index = recalls.length - 1; index >= 0; index -= 1) {
    if (Number(recalls[index].breakpoint) !== 0) {
      break;
    }
    successStreak += 1;
  }
  const intervals = [1, 3, 7, 14, 30];
  const intervalDays = intervals[Math.min(successStreak, intervals.length - 1)];
  const dueTime = baseTime + intervalDays * 24 * 60 * 60 * 1000;
  return {
    intervalDays,
    dueAt: new Date(dueTime).toISOString(),
    isDue: Date.now() >= dueTime,
  };
}

function renderBankDetailHeader(record, stage) {
  const showCuration = stage >= 6;
  const tags = (record.officialTags || []).map((tag) => tag.translatedName);
  const chain = record.humanChain || {};
  const reviewEntry = record.reviewEntry || {};
  const hot100 = record.hot100;
  return `
    <header class="bank-detail-head">
      <p class="bank-detail-number">LeetCode ${escapeHtml(record.id)} · ${escapeHtml(difficultyLabel(record.difficulty))}</p>
      <h1>${escapeHtml(record.titleCn)}</h1>
      <p>${escapeHtml(record.titleEn || "")}</p>
      <div class="bank-chip-row bank-chain-status">
        <span class="bank-chain-status-item"><i data-lucide="file-check-2"></i>官方事实可追溯</span>
        <span class="bank-chain-${escapeAttribute(chain.status || "conclusion-first")}"><i data-lucide="git-branch"></i>${escapeHtml(chain.label || "交接标题状态未记录")}</span>
        <span class="bank-chain-${escapeAttribute(reviewEntry.status || "missing")}"><i data-lucide="repeat-2"></i>${escapeHtml(reviewEntry.label || "复习入口未记录")}</span>
      </div>
      ${
        showCuration
          ? `<div class="bank-chip-row">
              ${hot100 ? `<span>${escapeHtml(hot100.chapterLabel)}</span><span class="bank-priority">${escapeHtml(hot100.priority)}</span><span>本地题单 · ${escapeHtml(hot100.checkedAt)}</span>` : ""}
              ${renderSystemFormChips(record)}
              ${tags.map((tag) => `<span>${escapeHtml(tag)}</span>`).join("")}
            </div>`
          : `<p class="bank-stage-hold">当前只展开事实与过程证据；标签、主分类和题解关联到方向确认阶段才出现。</p>`
      }
    </header>
  `;
}

function renderBankStageNavigation(record, stage) {
  const availableStages = record.humanChain?.availableStages || [1];
  return `
    <nav class="bank-stage-navigation" aria-label="当前推导阶段">
      <ol class="bank-stage-list">
        ${BANK_STAGES.map((item) => {
          const isCurrent = item.index === stage;
          const isAvailable = availableStages.includes(item.index) && item.index <= stage;
          const className = [isCurrent ? "active" : "", isAvailable ? "available" : "locked"]
            .filter(Boolean)
            .join(" ");
          return `
            <li class="${className}">
              ${
                isAvailable
                  ? `<a href="${bankHref({
                      view: state.bankView,
                      group: state.bankGroup,
                      q: state.bankQuery,
                      difficulty: state.bankDifficulty,
                      id: record.id,
                      stage: item.index,
                    })}" ${isCurrent ? 'aria-current="step"' : ""}>
                      <b>${String(item.index).padStart(2, "0")}</b>
                      <span>${escapeHtml(item.label)}</span>
                    </a>`
                  : `<div aria-disabled="true">
                      <b>${String(item.index).padStart(2, "0")}</b>
                      <span>${escapeHtml(item.label)}</span>
                      <i data-lucide="lock" aria-hidden="true"></i>
                    </div>`
              }
            </li>
          `;
        }).join("")}
      </ol>
    </nav>
  `;
}

function renderBankStageContent(record, stage, experiment = null) {
  switch (stage) {
    case 2:
      return renderBankStageTwo();
    case 3:
      return renderBankStageThree(record);
    case 4:
      return renderBankStageFour(record);
    case 5:
      return renderBankStageFive();
    case 6:
      return renderBankStageSix(record, experiment);
    case 7:
      return renderBankStageSeven(record);
    default:
      return renderBankStageOne(record);
  }
}

function renderBankStageOne(record) {
  const statement = sanitizeHtml(record.descriptionHtml);
  const isConclusionFirst = record.humanChain?.status === "conclusion-first";
  return `
    <section class="bank-fact-section" data-stage-panel="1">
      <div class="bank-section-heading">
        <span>01</span>
        <div>
          <h2>先只读原题事实</h2>
          <p>下面保持题面原样。先把事实、由事实推出的结论和你的猜测分开；数据范围、标签和题解还没有展开。</p>
        </div>
      </div>
      ${renderLiveHandoffCard(HANDOFFS[0], { compact: true })}
      <div class="bank-paper-prompt">
        <strong>读题结束时，纸上至少留下</strong>
        <p>输入是什么；要交回数量、值、下标、路径还是布尔值；示例怎样走到输出；题目保证什么、禁止什么；哪一句我还没读懂。</p>
      </div>
      ${
        isConclusionFirst
          ? `<div class="bank-solution-gate">
              <strong>这道题目前只有官方事实与旧式结论题解</strong>
              <p>本地文档没有留下九次交接，因此不会把旧题解伪装成现场推导。下面仍是完整官方题面；需要旧结论时，从页尾明确进入，并把它当作事后校验。</p>
            </div>`
          : ""
      }
      <div class="markdown-body bank-statement">${statement}</div>
    </section>
  `;
}

function renderBankStageTwo() {
  return `
    <section class="bank-fact-section" data-stage-panel="2">
      <div class="bank-section-heading">
        <span>02</span>
        <div>
          <h2>先照抄原句，再逐句扩写，最后合成一个人能执行的过程</h2>
          <p>还不要想对象清单或算法。先把关键原句原样留下，确认所指、执行者、第一步、重复动作、停止条件、交回内容、忽略后的具体错误和来源，最后才合成过程。</p>
        </div>
      </div>
      ${renderLiveHandoffCard(HANDOFFS[1], { compact: true })}
      <div class="bank-paper-prompt">
        <strong>阶段 2 的现场顺序</strong>
        <p>原句照抄 -> 消解所指 -> 写执行者和手中材料 -> 第一步 -> 重复动作 -> 改变或停止 -> 最后交回 -> 忽略后的具体错误 -> 标来源 -> 合成过程 -> 换一个最小例子复述。不能先写“核心过程”再补原句。</p>
      </div>
      <ol class="bank-question-list">
        <li>原句有没有先照抄，而不是先写自己的概括？</li>
        <li>“它、这个、该位置、之后、此时、前一个”分别指向哪个对象、位置或时刻？</li>
        <li>执行者手里有什么，第一步实际做什么；哪句话会把这一步变成“理解题意”或“分析关系”？</li>
        <li>反复比较、移动、选择、累加或检查的到底是什么，哪个条件会让动作改变或停止？</li>
        <li>最后交回值、位置、数量、路径还是布尔值，它属于哪个对象？</li>
        <li>忽略这句话会在哪一步产生什么具体错误输出？</li>
        <li>这条解释是事实、推论还是推测；推测有没有被错误拿去做后续证明？</li>
        <li>把全部记录按时间合成以后，另一个人能不能照着走完；换一个最小例子还能不能复述？</li>
      </ol>
      <div class="bank-paper-prompt">
        <strong>这里只固定两个观察位置</strong>
        <p>第一次变化要等慢过程走完再观察；第二次变化必须等数据范围之后，带着代价回到同一条过程取证。现在不提前回答变化内容。</p>
      </div>
      <div class="bank-reading-links">
        <a href="${docHref("LeetCode-系统复习/05-单题流程/单题推导标准卡.md")}">
          <i data-lucide="clipboard-list"></i>按标准卡写下自己的扩写
        </a>
        <a href="${docHref("LeetCode-系统复习/05-单题流程/小白读题现场示范.md")}">
          <i data-lucide="message-circle-more"></i>看小白怎样停下来问下一步
        </a>
      </div>
    </section>
  `;
}

function renderBankStageThree(record) {
  const handoff = normalizeBankHandoff(state.bankHandoff);
  const currentHandoff = HANDOFFS[handoff - 1];
  return `
    <section class="bank-fact-section" data-stage-panel="3" data-bank-handoff="${handoff}">
      <div class="bank-section-heading">
        <span>03</span>
        <div>
          <h2>先分对象，再走慢过程，最后只记录第一次变化</h2>
          <p>阶段 3 是三次独立交接。交接 3 先产生身份证据并填七列对象表；交接 4 才能用最小完整例子走最笨但正确的过程；交接 5 只记录谁发生变化、触发事件、变化前、变化后、答案确定时刻，以及为什么不是更早或更晚。</p>
        </div>
      </div>
      <nav class="bank-stage-subnavigation" aria-label="阶段 3 的三个独立交接">
        <ol class="bank-stage-subnav-list">
          ${HANDOFFS.slice(2, 5)
            .map((item) => {
              const itemHandoff = Number.parseInt(item.index, 10);
              const isCurrent = itemHandoff === handoff;
              return `
                <li class="${isCurrent ? "active" : ""}">
                  <a href="${bankHref({
                    view: state.bankView,
                    group: state.bankGroup,
                    q: state.bankQuery,
                    difficulty: state.bankDifficulty,
                    id: record.id,
                    stage: 3,
                    handoff: itemHandoff,
                  })}" ${isCurrent ? 'aria-current="step"' : ""}>
                    <span>交接 ${itemHandoff}</span>
                    <strong>${escapeHtml(item.stageTitle)}</strong>
                  </a>
                </li>
              `;
            })
            .join("")}
        </ol>
      </nav>
      <div class="bank-handoff-stack">
        ${renderLiveHandoffCard(currentHandoff, { compact: true })}
      </div>
      ${
        handoff === 4 && record.officialExamples?.length
          ? `<div class="bank-examples">
              <p class="bank-muted">用下面示例核对手工过程。示例只检查过程，不替代边界和反例。</p>
              ${record.officialExamples
                .map(
                  (example, index) => `
                    <div class="bank-example">
                      <span>示例 ${index + 1}</span>
                      <pre><code>输入：${escapeHtml(example.input || "")}\n输出：${escapeHtml(example.output || "")}${
                        example.explanation ? `\n解释：${escapeHtml(example.explanation)}` : ""
                      }</code></pre>
                    </div>
                  `
                )
                .join("")}
            </div>`
          : handoff === 4
            ? `<p class="bank-muted">当前快照没有结构化示例。</p>`
            : ""
      }
    </section>
  `;
}

function renderBankStageFour(record) {
  const requiredComplexity = record.complexity?.required || [];
  const advancedComplexity = record.complexity?.advanced || [];
  const complexityStatus = record.complexity?.status || "not-specified";
  const complexityLabels = {
    required: "题面有强制复杂度要求",
    "advanced-only": "只有进阶文字提到复杂度",
    "not-specified": "题面未规定复杂度",
  };
  const complexityNotes = {
    required: "先把题面强制要求当作必须满足的预算边界，再检查慢过程能否通过。",
    "advanced-only": "正文没有强制预算；进阶问题只能作为更高目标，不能冒充基础提交要求。",
    "not-specified": "题面没有给出复杂度承诺；只能从数据范围估算最坏操作量，不能编造官方要求。",
  };
  return `
    <section class="bank-fact-section" data-stage-panel="4">
      <div class="bank-section-heading">
        <span>04</span>
        <div>
          <h2>交接 6：数据范围与慢过程预算</h2>
          <p>先抄官方约束，再单独估算慢过程在最坏输入上的操作量并排除复杂度家族。冒出的方法记忆只能放进“待验证方向”，写全六项证据，仍然不能直接成为结论。</p>
        </div>
      </div>
      ${renderLiveHandoffCard(HANDOFFS[5], { compact: true })}
      <div class="bank-complexity-status bank-complexity-status-${escapeAttribute(complexityStatus)}">
        <span>${escapeHtml(complexityLabels[complexityStatus] || "复杂度状态未记录")}</span>
        <p>${escapeHtml(complexityNotes[complexityStatus] || "")}</p>
      </div>
      <div class="bank-constraint-block">
        <h3>官方约束</h3>
        ${
          record.constraints?.length
            ? `<ul>${record.constraints.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`
            : `<p class="bank-muted">当前快照没有结构化提示。</p>`
        }
      </div>
      <div class="bank-complexity-grid">
        <div>
          <h3>题面中与复杂度有关的句子</h3>
          ${
            requiredComplexity.length
              ? `<ul>${requiredComplexity.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`
              : `<p class="bank-muted">${
                  complexityStatus === "advanced-only"
                    ? "题面正文没有强制复杂度要求；只在“进阶”里提到一个可选目标。"
                    : "题面没有提取到强制复杂度句子。"
                }</p>`
          }
        </div>
        <div>
          <h3>题面“进阶”文字提到的方向</h3>
          ${
            advancedComplexity.length
              ? `<ul>${advancedComplexity.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`
              : `<p class="bank-muted">题面没有提取到“进阶”文字。</p>`
          }
        </div>
      </div>
      <p class="bank-source-note">这两栏是从题面文字提取的句子，不是平台提供的独立复杂度字段。</p>
      ${record.complexity?.note ? `<p class="bank-source-note">${escapeHtml(record.complexity.note)}</p>` : ""}
      <div class="bank-budget-prompt">
        <strong>接下来由你补上的三层</strong>
        <p>官方事实：上面已经列出。操作预算：最慢的人工过程大约重复多少次？排除范围：哪些复杂度家族不能稳定承受最坏输入？方法记忆另写成六项待验证方向，不把熟悉感当成选择依据。</p>
      </div>
    </section>
  `;
}

function renderBankStageFive() {
  return `
    <section class="bank-fact-section" data-stage-panel="5">
      <div class="bank-section-heading">
        <span>05</span>
        <div>
          <h2>带着预算第二次捕捉变化</h2>
          <p>第一次变化只说明过程里发生了什么。现在带着操作预算重看，找出真正重复、会失效或可复用的工作，再写清未来需要哪些操作。</p>
        </div>
      </div>
      ${renderLiveHandoffCard(HANDOFFS[6], { compact: true })}
      <ol class="bank-question-list">
        <li>哪份工作被反复做，保留什么历史才能不再重扫？</li>
        <li>哪批候选会在同一个事件后一起失效，为什么可以安全丢掉？</li>
        <li>同一个子问题会不会从多条路径重复到达，需要复用吗？</li>
        <li>哪条读取、删除或结算顺序不能交换，交换后在哪个最小输入上先出错？</li>
      </ol>
    </section>
  `;
}

function renderBankStageSix(record, experiment = null) {
  const solution = record.solution;
  return `
    <section class="bank-fact-section" data-stage-panel="6">
      <div class="bank-section-heading">
        <span>06</span>
        <div>
          <h2>交接 8：比较候选，确认算法方向</h2>
          <p>现在才允许具体方法名进入比较。候选必须能承担交接 7 的查询、插入、删除、取极值或恢复现场，并通过交接 6 的预算。</p>
        </div>
      </div>
      ${renderLiveHandoffCard(HANDOFFS[7], { compact: true })}
      <ol class="bank-question-list">
        <li>这个候选消除了第二次变化里的哪份重复劳动或失效扫描？</li>
        <li>它需要哪些操作，时间和额外空间在当前范围里是否允许？</li>
        <li>有真实替代方向时，它在当前题目哪个条件下失效或代价过高？</li>
        <li>没有形成真实歧义时，我检查过的熟悉替代方向为什么不能承担当前操作？</li>
        <li>我能不能不报方法名，先用完整因果句说清“为什么必须是这类操作”？</li>
      </ol>
      <div class="experiment-order-warning">
        <strong>先写自己的方向确认句，再往下比较</strong>
        <p>下面的记录是事后校验，不是替你生成结论。先回答支撑操作、失效条件和代价；还答不出，就退回交接 7。</p>
      </div>
      ${
        experiment
          ? renderAnalysisExperiment(experiment, record)
          : `<div class="bank-solution-gate">
              <strong>本题还没有 v2 实验记录</strong>
              <p>这里不补造候选，也不把旧题解的结论伪装成现场推导。继续使用上面的问题写自己的比较；已有题解只能作为事后校验入口。</p>
            </div>`
      }
      ${
        solution
          ? `<div class="bank-solution-gate">
              <strong>方向确认以后，再用正式文档校验</strong>
              <p>先自己写出方向确认句，再打开现有题解。若还说不清“为什么需要这些操作”，先退回交接 7 或交接 6。</p>
              <div class="bank-reading-links">
                <a href="${docHref(solution.path, solution.reasoningAnchor)}"><i data-lucide="git-branch"></i>人的推导</a>
                <a href="${docHref(solution.path, solution.answerAnchor)}"><i data-lucide="shield-check"></i>答案与不变量</a>
              </div>
            </div>`
          : `<p class="bank-muted">当前快照没有关联到本地题目文档。</p>`
      }
    </section>
  `;
}

function renderAnalysisExperiment(experiment, record = null) {
  const paths = Array.isArray(experiment.paths) ? experiment.paths : [];
  const selected = paths.find((path) => path.id === experiment.selectedPath) || null;
  const migrationLabel = {
    "complete-human-chain": "作者事后重建链可复核",
    "post-hoc-pending-migration": "作者事后重建链未完整",
  }[experiment.migrationStatus] || "迁移状态未记录";
  const userClosedBookTested = paths.some(
    (path) => path.evidence?.userClosedBook === "complete"
  );
  const runtimeTested = paths.some(
    (path) => path.evidence?.verifiedRuntime === "complete"
  );
  const groups = [
    { status: "main", title: "主方向", description: "作者复核事实、因果闭包与代码定位；不代表自然可达或已经掌握。" },
    { status: "alternative", title: "合法替代", description: "方案本身合法，保留下来用于查漏和比较适用边界。" },
    { status: "superseded", title: "被预算淘汰", description: "最笨过程本身正确，但最坏代价不能稳定承受。" },
    { status: "rejected", title: "被门槛或反例淘汰", description: "留下最早失败位置，避免只记结果而忘记为什么失效。" },
  ];
  return `
    <section class="bank-experiment" aria-label="候选比较与方向确认实验">
      <div class="bank-experiment-head">
        <div>
          <span class="bank-aside-label">作者事后重建记录</span>
          <h3>${escapeHtml(experiment.selectedMethod || "未记录主方向")}</h3>
          <p>先比较候选是否由题面事实产生、是否闭合因果、是否逐段落到代码，再讨论哪条更适合长期复习。</p>
        </div>
        <span class="experiment-migration">${escapeHtml(migrationLabel)}</span>
      </div>
      <div class="experiment-evidence-warning">
        <strong>这份记录不是你的闭卷证据</strong>
        <p>${
          userClosedBookTested || runtimeTested
            ? `当前记录中${userClosedBookTested ? "已有本人闭卷记录" : "仍无本人闭卷记录"}，${runtimeTested ? "已有运行验证记录" : "仍无运行验证记录"}。`
            : "当前实验记录中的本人闭卷和运行验证都标为“未测试”。作者能复述因果链，不等于你能不看资料重建。"
        }</p>
      </div>
      <div class="experiment-decision">
        <div>
          <span>为什么主方向胜出</span>
          <p>${escapeHtml(experiment.selectedReason || "未记录选择理由")}</p>
        </div>
        <div>
          <span>已经实际检查过的替代方向</span>
          <p>${escapeHtml(experiment.checkedAlternative || "没有记录已检查的替代方向")}</p>
        </div>
      </div>
      ${groups
        .map((group) => {
          const groupPaths = paths.filter((path) => path.status === group.status);
          if (!groupPaths.length) {
            return "";
          }
          return `
            <section class="experiment-group">
              <div class="experiment-group-head">
                <span class="experiment-status experiment-status-${escapeAttribute(group.status)}">${escapeHtml(group.title)}</span>
                <strong>${groupPaths.length} 条</strong>
                <p>${escapeHtml(group.description)}</p>
              </div>
              <div class="experiment-path-list">
                ${groupPaths
                  .map((path) => renderExperimentPath(path, selected?.id === path.id))
                  .join("")}
              </div>
            </section>
          `;
        })
        .join("")}
      <p class="experiment-score-disclaimer">
        六维评分和总分都是作者事后评分，只用于同一道题内部比较候选，不能证明已经理解，也不能证明学习效果。事实错误仍是一票否决；只有本人闭卷时第一次卡住的位置，才是真实复习断点。
      </p>
      ${selected ? renderExperimentNextSteps(selected, experiment) : ""}
      ${selected ? renderExperimentCodeMappings(selected, experiment) : ""}
      ${selected ? renderReviewExtraction(selected, experiment) : ""}
      ${renderExperimentReferences(experiment, record)}
    </section>
  `;
}

function renderExperimentPath(path, isSelected) {
  const gates = Object.entries(EXPERIMENT_GATE_LABELS)
    .map(
      ([key, label]) => `
        <span class="experiment-gate ${path[key] ? "is-pass" : "is-fail"}">
          <i data-lucide="${path[key] ? "check" : "x"}"></i>${escapeHtml(label)}
        </span>
      `
    )
    .join("");
  const evidence = Object.entries(EXPERIMENT_EVIDENCE_LABELS)
    .map(([key, label]) => {
      const state = path.evidence?.[key] || "not-tested";
      const icon = state === "complete" ? "check" : state === "failed" ? "x" : state === "partial" ? "circle-alert" : "minus";
      return `
        <span class="experiment-evidence-state is-${escapeAttribute(state)}">
          <i data-lucide="${icon}"></i>
          <span>${escapeHtml(label)}</span>
          <strong>${escapeHtml(EXPERIMENT_EVIDENCE_STATE_LABELS[state] || state)}</strong>
        </span>
      `;
    })
    .join("");
  const scores = Object.entries(EXPERIMENT_DIMENSION_LABELS)
    .map(
      ([key, label]) => `
        <span class="experiment-score">
          <small>${escapeHtml(label)}</small>
          <strong>${Number(path.scores?.[key] ?? 0)}</strong>
          <span>/4</span>
        </span>
      `
    )
    .join("");
  const total = Object.keys(EXPERIMENT_DIMENSION_LABELS).reduce(
    (sum, key) => sum + Number(path.scores?.[key] ?? 0),
    0
  );
  const lowest = experimentLowestDimensions(path);
  return `
    <article class="experiment-path ${isSelected ? "is-selected" : ""}">
      <header class="experiment-path-head">
        <span class="experiment-path-index">${isSelected ? "SELECTED" : escapeHtml(path.status.toUpperCase())}</span>
        <div>
          <h4>${escapeHtml(path.label || path.id)}</h4>
        </div>
        <span class="experiment-total"><strong>${total}</strong><small>/24</small></span>
      </header>
      <div class="experiment-path-fit">
        <span>这条路径为什么能从当前题面成立</span>
        <p>${escapeHtml(path.authorSummary || "没有记录作者判断")}</p>
      </div>
      <div class="experiment-method-boundary">
        <div>
          <span>自然起点</span>
          <p>${escapeHtml(path.naturalStartingPoint || "未记录")}</p>
        </div>
        <div>
          <span>边界</span>
          <p>${escapeHtml(path.boundary || "未记录")}</p>
        </div>
        <div>
          <span>必要提示</span>
          <p>${escapeHtml(path.necessaryPrompt || "未记录")}</p>
        </div>
      </div>
      <div class="experiment-stage-evidence">
        <div>
          <span>作者标注的最早坐标</span>
          <strong>${escapeHtml(formatExperimentStage(path.firstSeenStage))}</strong>
        </div>
        <div>
          <span>作者标注的最早失败坐标</span>
          <strong>${escapeHtml(formatExperimentStage(path.earliestFailure))}</strong>
        </div>
      </div>
      <div class="experiment-gates" aria-label="三项文档复核门槛">${gates}</div>
      <div class="experiment-evidence-states" aria-label="三层证据状态">${evidence}</div>
      <div class="experiment-scores" aria-label="六维作者事后评分">${scores}</div>
      <div class="experiment-bottleneck">
        <span>最低瓶颈维度</span>
        <strong>${escapeHtml(lowest.labels.join(" / "))} · ${lowest.score}/4</strong>
      </div>
    </article>
  `;
}

function experimentLowestDimensions(path) {
  const entries = Object.entries(EXPERIMENT_DIMENSION_LABELS).map(([key, label]) => ({
    key,
    label,
    score: Number(path.scores?.[key] ?? 0),
  }));
  const lowestScore = Math.min(...entries.map((entry) => entry.score));
  return {
    score: lowestScore,
    labels: entries.filter((entry) => entry.score === lowestScore).map((entry) => entry.label),
  };
}

function renderExperimentNextSteps(selected, experiment) {
  const steps = [];
  if (selected.evidence?.authorReview !== "complete") {
    steps.push("先回到题面、约束和最小反例，把作者判断与事实重新对齐。");
  }
  if (selected.evidence?.userClosedBook !== "complete") {
    steps.push("关闭题解，只看原题和当前路径名，按七阶段复述；记录第一次卡住的位置。");
  }
  if (selected.evidence?.verifiedRuntime !== "complete") {
    steps.push("独立写出 Java 代码，运行官方示例、边界输入和当前路径对应的反例。");
  }
  if (!selected.codeMappings?.length) {
    steps.push("把对象、动作、状态、更新顺序和反例逐项映射到真实代码行。");
  }
  steps.push("把本次断点、复述结果和运行结果写回复习闭环，再决定下一道题是否换分析路径。");
  return `
    <section class="experiment-next-steps" aria-label="主方向的生产与复习步骤">
      <div>
        <span class="bank-aside-label">下一步生产</span>
        <h3>把作者可复核的路径变成你需要亲自走通的闭环</h3>
        <p>${escapeHtml(experiment.experimentDate || "日期未记录")} 的实验只确认候选结构可比，不确认你已掌握。</p>
      </div>
      <ol>${steps.map((step) => `<li>${escapeHtml(step)}</li>`).join("")}</ol>
    </section>
  `;
}

function formatExperimentStage(stage) {
  if (!Number.isInteger(stage)) {
    return "没有形成失败";
  }
  const bankStage = BANK_STAGES[stage - 1];
  return bankStage ? `阶段 ${stage} · ${bankStage.label}` : `阶段 ${stage}`;
}

function renderExperimentCodeMappings(selected, experiment) {
  const mappings = Array.isArray(selected.codeMappings) ? selected.codeMappings : [];
  if (!mappings.length) {
    return `
      <div class="experiment-code-empty">
        <strong>代码映射尚未迁移</strong>
        <p>这条方向仍可比较，但不能声称已经能从对象一路闭卷走到代码。迁移完成前只作为事后校验。</p>
      </div>
    `;
  }
  const solutionPath = experiment.references?.solutionPath;
  return `
    <section class="experiment-code-section">
      <div class="experiment-code-head">
        <div>
          <span class="bank-aside-label">交接 9 的代码定位</span>
          <h3>对象、动作、状态和反例逐行对应</h3>
        </div>
        ${
          solutionPath
            ? `<a href="${docHref(solutionPath, experiment.references.codeAnchor)}">代码锚点<i data-lucide="arrow-up-right"></i></a>`
            : ""
        }
      </div>
      <div class="bank-table-scroll">
        <table class="experiment-code-table">
          <thead>
            <tr>
              <th>题目对象</th>
              <th>人工动作</th>
              <th>操作要求</th>
              <th>状态变量</th>
              <th>Java 代码位置</th>
              <th>更新顺序或不变量</th>
              <th>对应反例</th>
            </tr>
          </thead>
          <tbody>
            ${mappings
              .map(
                (mapping) => `
                  <tr>
                    <td data-label="题目对象">${escapeHtml(mapping.object || "")}</td>
                    <td data-label="人工动作">${escapeHtml(mapping.action || "")}</td>
                    <td data-label="操作要求">${escapeHtml(mapping.operation || "")}</td>
                    <td data-label="状态变量"><code>${escapeHtml(mapping.state || "")}</code></td>
                    <td data-label="Java 代码位置"><code>${escapeHtml(mapping.codeAnchor || "")}</code></td>
                    <td data-label="更新顺序或不变量">${escapeHtml(mapping.invariant || "")}</td>
                    <td data-label="对应反例">${escapeHtml(mapping.counterexample || "")}</td>
                  </tr>
                `
              )
              .join("")}
          </tbody>
        </table>
      </div>
    </section>
  `;
}

function renderReviewExtraction(selected, experiment) {
  const extraction = experiment.reviewExtraction;
  if (!extraction || extraction.selectedPath !== selected.id) {
    return "";
  }
  const levels = Array.isArray(extraction.levels) ? extraction.levels : [];
  const expectedLevels = ["L0", "L1", "L2", "L3"];
  if (levels.map((level) => level.level).join("|") !== expectedLevels.join("|")) {
    return "";
  }
  const earliestReturns = Array.isArray(extraction.earliestReturns)
    ? extraction.earliestReturns
    : [];
  const commonErrors = Array.isArray(extraction.commonErrors)
    ? extraction.commonErrors
    : [];
  const closedBookState = selected.evidence?.userClosedBook || "not-tested";
  const runtimeState = selected.evidence?.verifiedRuntime || "not-tested";
  return `
    <section class="review-extraction" data-review-extraction="true" aria-label="每日温度四层复习提取">
      <div class="review-extraction-head">
        <div>
          <span class="bank-aside-label">复习提取 · 作者准备材料</span>
          <h3>先从 L0 闭卷写，卡住后才看最小提示</h3>
          <p>这份材料规定从哪一层开始、每一层先写什么、卡住时最多看什么，以及什么证据才算恢复；它不是你的闭卷记录。</p>
        </div>
        <span class="review-extraction-pilot">739 · 样板</span>
      </div>
      <div class="review-extraction-boundary">
        <strong>这是作者准备的材料，不是本人闭卷记录</strong>
        <p>当前主路径本人闭卷：${escapeHtml(EXPERIMENT_EVIDENCE_STATE_LABELS[closedBookState] || closedBookState)}；运行验证：${escapeHtml(EXPERIMENT_EVIDENCE_STATE_LABELS[runtimeState] || runtimeState)}。未完成真实闭卷和运行记录前，只能验证材料是否可执行，不能证明学习效果。</p>
      </div>
      <div class="review-extraction-question">
        <span>闭卷第一问</span>
        <p>${escapeHtml(extraction.firstQuestion || "")}</p>
      </div>
      <div class="review-extraction-levels">
        ${levels
          .map(
            (level) => `
              <article class="review-extraction-level" data-review-level="${escapeAttribute(level.level || "")}">
                <header>
                  <span class="review-extraction-level-code">${escapeHtml(level.level || "")}</span>
                  <div>
                    <strong>${escapeHtml(level.label || "")}</strong>
                    <small>${level.level === "L0" ? "无方法提示" : "卡住后再用最小提示"}</small>
                  </div>
                </header>
                <div class="review-extraction-field">
                  <span>不看资料先写什么</span>
                  <p>${escapeHtml(level.writeFirst || "")}</p>
                </div>
                <div class="review-extraction-field">
                  <span>卡住后才允许看的最小提示</span>
                  <p>${escapeHtml(level.minimumHint || "")}</p>
                </div>
                <div class="review-extraction-field review-extraction-recovery">
                  <span>什么证据算恢复</span>
                  <p>${escapeHtml(level.recoveryEvidence || "")}</p>
                </div>
              </article>
            `
          )
          .join("")}
      </div>
      <div class="review-extraction-diagnostics">
        <section class="review-extraction-diagnostic">
          <div class="review-extraction-diagnostic-head">
            <span>最早回退</span>
            <strong>不是从头重看，只退到第一次说不清的地方</strong>
          </div>
          <ol class="review-extraction-return-list">
            ${earliestReturns
              .map(
                (item) => `
                  <li>
                    <span>${escapeHtml(formatExperimentStage(item.breakpoint))}</span>
                    <p>${escapeHtml(item.symptom || "")}</p>
                    <strong>${escapeHtml(item.paperAction || "")}</strong>
                  </li>
                `
              )
              .join("")}
          </ol>
        </section>
        <section class="review-extraction-diagnostic">
          <div class="review-extraction-diagnostic-head">
            <span>常见错误</span>
            <strong>每个错误都配一个会立刻暴露它的小输入</strong>
          </div>
          <ol class="review-extraction-error-list">
            ${commonErrors
              .map(
                (item) => `
                  <li>
                    <p>${escapeHtml(item.error || "")}</p>
                    <code>${escapeHtml(item.counterexample || "")}</code>
                    <span>最早退回 ${escapeHtml(formatExperimentStage(item.earliestReturn))}</span>
                  </li>
                `
              )
              .join("")}
          </ol>
        </section>
      </div>
      <div class="review-extraction-next">
        <span>下一次唯一纸面动作</span>
        <p>${escapeHtml(extraction.nextPaperAction || "")}</p>
      </div>
    </section>
  `;
}

function renderExperimentReferences(experiment, record = null) {
  const references = experiment.references || {};
  const links = [
    record
      ? {
          href: bankHref({
            view: state.bankView,
            group: state.bankGroup,
            q: state.bankQuery,
            difficulty: state.bankDifficulty,
            id: record.id,
            stage: 1,
          }),
          icon: "file-text",
          label: "回到本题原题事实",
        }
      : null,
    references.solutionPath && references.reasoningAnchor
      ? { href: docHref(references.solutionPath, references.reasoningAnchor), icon: "git-branch", label: "题目文档推导" }
      : null,
    references.solutionPath && references.answerAnchor
      ? { href: docHref(references.solutionPath, references.answerAnchor), icon: "shield-check", label: "答案与不变量" }
      : null,
    references.coreModelPath && references.coreModelAnchor
      ? { href: docHref(references.coreModelPath, references.coreModelAnchor), icon: "boxes", label: "核心模型" }
      : null,
    references.solutionPath && references.codeAnchor
      ? { href: docHref(references.solutionPath, references.codeAnchor), icon: "braces", label: "Java 代码锚点" }
      : null,
    record?.solution?.path && record.reviewEntry?.anchor
      ? {
          href: docHref(record.solution.path, record.reviewEntry.anchor),
          icon: "repeat-2",
          label: "本题复习闭环",
        }
      : null,
  ].filter(Boolean);
  if (!links.length) {
    return "";
  }
  return `
    <nav class="bank-reading-links experiment-references" aria-label="正式文档校验入口">
      ${links
        .map(
          (link) => `
            <a href="${escapeAttribute(link.href)}">
              <i data-lucide="${link.icon}"></i>${escapeHtml(link.label)}
            </a>
          `
        )
        .join("")}
    </nav>
  `;
}

function renderBankStageSeven(record) {
  return `
    <section class="bank-fact-section" data-stage-panel="7">
      <div class="bank-section-heading">
        <span>07</span>
        <div>
          <h2>交接 9：状态、更新顺序、不变量、代码和反例</h2>
          <p>从这里开始只讨论实现。任何一项都必须能回到交接 3 的对象、交接 5 的第一次变化和交接 7 的第二次变化。</p>
        </div>
      </div>
      ${renderLiveHandoffCard(HANDOFFS[8], { compact: true })}
      <ol class="bank-question-list">
        <li>每个状态在题目世界里代表什么，覆盖哪段对象，何时被读取和更新？</li>
        <li>初始值、停止条件和答案时机分别对应现实过程中的哪一刻？</li>
        <li>交换两个更新动作后，哪一个最小输入会产生错误结果？</li>
        <li>不变量为什么能证明不会漏、不会多、不会误删？</li>
        <li>每一段代码对应哪个对象、状态和动作，关闭资料后能否重建？</li>
      </ol>
      <details class="bank-code-gate">
        <summary>
          <span>
            <strong>我已经完成方向确认，展开签名与 Java 模板</strong>
            <small>如果还说不清主方向、所需操作和适用边界，先不要展开。</small>
          </span>
          <i data-lucide="chevron-down"></i>
        </summary>
        <div class="bank-code-body">
          <p>${escapeHtml(renderSignatureText(record.signature))}</p>
          <pre><code class="language-java">${escapeHtml(record.javaTemplate || "当前快照没有 Java 模板。")}</code></pre>
        </div>
      </details>
      <details class="bank-official-hints">
        <summary>
          <span>
            <strong>查看平台提示（可能提前泄露思考方向）</strong>
            <small>${record.officialHints?.length || 0} 条官方提示，只在实现链完成以后用来校验自己的方向。</small>
          </span>
          <i data-lucide="chevron-down"></i>
        </summary>
        <ol>
          ${
            record.officialHints?.length
              ? record.officialHints.map((hint) => `<li>${sanitizeHtml(hint)}</li>`).join("")
              : "<li>当前快照没有官方提示。</li>"
          }
        </ol>
      </details>
    </section>
  `;
}

function renderBankStageGate(record, stage) {
  const handoff = stage === 3 ? normalizeBankHandoff(state.bankHandoff) : null;
  const current = handoff ? HANDOFFS[handoff - 1] : BANK_STAGES[stage - 1];
  const currentIndex = handoff || stage;
  const availableStages = record.humanChain?.availableStages || [1];
  const stagePosition = availableStages.indexOf(stage);
  const previous = handoff
    ? handoff === 3
      ? { stage: 2, handoff: null }
      : { stage: 3, handoff: handoff - 1 }
    : stagePosition > 0
      ? { stage: availableStages[stagePosition - 1], handoff: null }
      : null;
  const next = handoff
    ? handoff === 5
      ? availableStages.includes(4)
        ? { stage: 4, handoff: null }
        : null
      : { stage: 3, handoff: handoff + 1 }
    : stagePosition >= 0 && stagePosition < availableStages.length - 1
      ? { stage: availableStages[stagePosition + 1], handoff: null }
      : null;
  const legacySolution =
    !next && record.humanChain?.status !== "complete" && record.solution
      ? record.solution
      : null;
  const previousLabel = handoff ? "返回上一份交接" : "回到上一阶段";
  const nextLabel = handoff && handoff < 5 ? "继续到下一份交接" : current.next;
  return `
    <section class="bank-stage-gate" data-stage-gate="${stage}" aria-label="阶段出口">
      <div>
        <span>当前 ${String(currentIndex).padStart(2, "0")} / 07 · ${escapeHtml(current.handoff)}</span>
        <strong>${escapeHtml(current.label)}</strong>
        <p>继续前，纸上先留下：${escapeHtml(current.evidence)}</p>
      </div>
      <div class="bank-stage-gate-actions">
        ${
          previous
            ? `<a class="secondary-button compact" href="${bankHref({
                view: state.bankView,
                group: state.bankGroup,
                q: state.bankQuery,
                difficulty: state.bankDifficulty,
                id: record.id,
                stage: previous.stage,
                handoff: previous.handoff ?? state.bankHandoff,
              })}"><i data-lucide="arrow-left"></i>${previousLabel}</a>`
            : ""
        }
        ${
          next
            ? `<a class="primary-button compact" href="${bankHref({
                view: state.bankView,
                group: state.bankGroup,
                q: state.bankQuery,
                difficulty: state.bankDifficulty,
                id: record.id,
                stage: next.stage,
                handoff: next.handoff ?? state.bankHandoff,
              })}">${escapeHtml(nextLabel)}<i data-lucide="arrow-right"></i></a>`
            : legacySolution
              ? `<a class="secondary-button compact" href="${docHref(legacySolution.path, legacySolution.reasoningAnchor)}"><i data-lucide="file-search"></i>查看旧式结论题解</a>
                 <a class="primary-button compact" href="${bankHref({
                   view: state.bankView,
                   group: state.bankGroup,
                   q: state.bankQuery,
                   difficulty: state.bankDifficulty,
                 })}">返回题目列表<i data-lucide="arrow-right"></i></a>`
              : `<a class="primary-button compact" href="${bankHref({
                  view: state.bankView,
                  group: state.bankGroup,
                  q: state.bankQuery,
                  difficulty: state.bankDifficulty,
                })}">${escapeHtml(current.next)}<i data-lucide="arrow-right"></i></a>`
        }
      </div>
    </section>
  `;
}

function renderBankDetailAside(record, stage) {
  const sourceSha = record.sourceFactsSha256 ? record.sourceFactsSha256.slice(0, 12) : "未记录";
  const showCuration = stage >= 6;
  const chain = record.humanChain || {};
  const reviewEntry = record.reviewEntry || {};
  return `
    <aside class="bank-detail-aside">
      <section>
        <span class="bank-aside-label">事实源</span>
        <a href="${escapeAttribute(record.sourceUrl || "#")}" target="_blank" rel="noreferrer">
          打开 LeetCode 原题<i data-lucide="external-link"></i>
        </a>
        <dl class="bank-source-facts">
          <div><dt>核验日期</dt><dd>${escapeHtml(record.sourceCheckedAt || "未记录")}</dd></div>
          <div><dt>快照摘要</dt><dd><code>${escapeHtml(sourceSha)}</code></dd></div>
          <div><dt>交接标题</dt><dd>${escapeHtml(chain.label || "未记录")} · ${(chain.completedHandoffs || []).length}/9</dd></div>
          <div><dt>复习字段</dt><dd>${escapeHtml(reviewEntry.label || "未记录")}；不代表已复习</dd></div>
          ${
            showCuration
              ? `<div><dt>体系形态</dt><dd>${escapeHtml((record.systemForms || []).map((form) => form.label).join(" / ") || "未分类")}</dd></div>`
              : ""
          }
        </dl>
      </section>
      <section>
        <span class="bank-aside-label">怎样区分</span>
        <p><strong>官方事实</strong>来自题面快照。</p>
        <p><strong>本地策展信息</strong>到方向确认阶段才展开，不冒充平台评级。</p>
        <p><strong>Java 模板</strong>只是函数签名，不证明算法方向。</p>
      </section>
      <section>
        <span class="bank-aside-label">当前断点</span>
        <p>${
          chain.status === "complete"
            ? `现在停留在阶段 ${stage}。如果这一份纸面证据还写不出，就退回上一阶段；不要用打开题解替代当前证据。`
            : "这道题的本地文档没有齐全的九次交接标题。当前只列官方事实与标题状态；旧题解入口明确标成事后校验。"
        }</p>
        <a href="${docHref("学习看板/单题复习工作台.md")}">记录本题断点<i data-lucide="arrow-right"></i></a>
      </section>
    </aside>
  `;
}

function renderSignatureText(signature) {
  if (!signature?.name) {
    return "当前快照没有结构化函数签名。";
  }
  const params = (signature.params || [])
    .map((param) => `${param.type || "unknown"} ${param.name || ""}`.trim())
    .join(", ");
  const returnType = signature.return?.type || "unknown";
  return `${signature.name}(${params}) -> ${returnType}`;
}

function sanitizeHtml(fragment) {
  if (!window.DOMPurify) {
    return "";
  }
  return DOMPurify.sanitize(fragment || "", {
    ADD_ATTR: ["target", "rel"],
  });
}

function stripHtmlText(fragment) {
  if (!fragment) {
    return "";
  }
  const documentFragment = new DOMParser().parseFromString(String(fragment), "text/html");
  return documentFragment.body?.textContent || "";
}

function renderBankError(error) {
  return `
    <div class="error-state">
      <i data-lucide="database-zap"></i>
      <h1>题库暂时无法读取</h1>
      <p>${escapeHtml(error.message)}</p>
      <p>请先运行 <code>python3 site/build.py</code>，确认生成了 <code>_site/assets/fact-bank.json</code>。</p>
      <a class="primary-button" href="#/">返回学习首页</a>
    </div>
  `;
}

function handleContentControls(event) {
  handleReviewControls(event);
  handleBankControls(event);
  handleBankEvidenceControls(event);
}

function handleBankEvidenceControls(event) {
  const target = event.target;
  if (target instanceof HTMLInputElement && target.matches("[data-bank-evidence-import]")) {
    importBankEvidenceFile(target);
    return;
  }
  const comparisonPanel = target.closest?.("[data-bank-blind-comparison]");
  if (
    comparisonPanel &&
    target.matches(
      "[data-bank-comparison-verdict], [data-bank-comparison-evidence], [data-bank-comparison-probe], [data-bank-comparison-correction]"
    )
  ) {
    const attemptId = comparisonPanel.dataset.attemptId;
    const scheduleKey = `comparison:${attemptId}`;
    window.clearTimeout(bankEvidenceSaveTimers.get(scheduleKey));
    const timer = window.setTimeout(() => {
      saveBlindComparisonDraft(comparisonPanel);
      bankEvidenceSaveTimers.delete(scheduleKey);
    }, BANK_EVIDENCE_SAVE_DELAY);
    bankEvidenceSaveTimers.set(scheduleKey, timer);
    return;
  }
  if (!(target instanceof HTMLTextAreaElement)) {
    return;
  }
  if (target.matches("[data-bank-blind-answer]")) {
    const panel = target.closest("[data-bank-blind-attempt]");
    if (!panel) {
      return;
    }
    const scheduleKey = `blind:${panel.dataset.problemId}`;
    window.clearTimeout(bankEvidenceSaveTimers.get(scheduleKey));
    const timer = window.setTimeout(() => {
      saveBlindDraft(panel);
      bankEvidenceSaveTimers.delete(scheduleKey);
    }, BANK_EVIDENCE_SAVE_DELAY);
    bankEvidenceSaveTimers.set(scheduleKey, timer);
    return;
  }
  if (!target.matches("[data-bank-evidence-textarea]")) {
    return;
  }
  const panel = target.closest("[data-bank-evidence-entry]");
  if (!panel) {
    return;
  }
  const scheduleKey = `${panel.dataset.problemId}:${panel.dataset.stage}:${panel.dataset.handoff}`;
  window.clearTimeout(bankEvidenceSaveTimers.get(scheduleKey));
  const timer = window.setTimeout(() => {
    saveBankEvidenceText(panel, target.value, { announce: false });
    bankEvidenceSaveTimers.delete(scheduleKey);
  }, BANK_EVIDENCE_SAVE_DELAY);
  bankEvidenceSaveTimers.set(scheduleKey, timer);
}

function handleBankControls(event) {
  const target = event.target;
  if (!(target instanceof HTMLInputElement || target instanceof HTMLSelectElement)) {
    return;
  }
  if (target.id === "bank-query") {
    state.bankQuery = target.value;
  } else if (target.id === "bank-group-filter") {
    state.bankGroup = target.value;
  } else if (target.id === "bank-difficulty-filter") {
    state.bankDifficulty = normalizeBankDifficulty(target.value);
  } else {
    return;
  }
  const results = document.querySelector("#bank-results");
  if (results) {
    results.innerHTML = renderBankResults();
    refreshIcons();
  }
}

function handleReviewControls(event) {
  const target = event.target;
  if (!(target instanceof HTMLInputElement || target instanceof HTMLSelectElement)) {
    return;
  }
  if (target.id === "review-query") {
    state.reviewQuery = target.value;
  } else if (target.id === "review-status-filter") {
    state.reviewFilter = normalizeReviewFilter(target.value);
  } else if (target.id === "review-priority-filter") {
    state.reviewPriority = target.value;
  } else if (target.id === "review-difficulty-filter") {
    state.reviewDifficulty = target.value;
  } else {
    return;
  }
  const queue = document.querySelector("#review-queue");
  if (queue) {
    queue.innerHTML = renderReviewQueue();
    refreshIcons();
  }
}

function handleContentClick(event) {
  const evidenceExportButton = event.target.closest("[data-bank-evidence-export]");
  if (evidenceExportButton) {
    exportBankEvidence();
    return;
  }

  const evidenceSaveButton = event.target.closest("[data-bank-evidence-save]");
  if (evidenceSaveButton) {
    const panel = evidenceSaveButton.closest("[data-bank-evidence-entry]");
    const textarea = panel?.querySelector("[data-bank-evidence-textarea]");
    if (panel && textarea) {
      saveBankEvidenceText(panel, textarea.value, { announce: true });
    }
    return;
  }

  const blindSealButton = event.target.closest("[data-bank-blind-seal]");
  if (blindSealButton) {
    const panel = blindSealButton.closest("[data-bank-blind-attempt]");
    const attestation = panel?.querySelector("[data-bank-blind-attest]");
    const feedback = panel?.querySelector("[data-bank-blind-feedback]");
    if (!panel || !attestation || !feedback) {
      return;
    }
    if (!attestation.checked) {
      feedback.textContent = "先确认页面边界和这次试写确实发生在密封之前，再密封。";
      return;
    }
    commitBlindAttempt(panel, feedback);
    return;
  }

  const comparisonSaveButton = event.target.closest("[data-bank-comparison-save]");
  if (comparisonSaveButton) {
    const panel = comparisonSaveButton.closest("[data-bank-blind-comparison]");
    const attestation = panel?.querySelector("[data-bank-comparison-attest]");
    const feedback = panel?.querySelector("[data-bank-comparison-feedback]");
    if (!panel || !attestation || !feedback) {
      return;
    }
    if (!attestation.checked) {
      feedback.textContent = "先确认已经逐交接对照参考，且清楚保存结果不会覆盖原始快照。";
      return;
    }
    commitBlindComparison(panel, feedback);
    return;
  }

  const recallSaveButton = event.target.closest("[data-bank-recall-save]");
  if (recallSaveButton) {
    const panel = recallSaveButton.closest("[data-bank-evidence-entry]");
    const changedCondition = panel?.querySelector("[data-bank-recall-condition]");
    const breakpoint = panel?.querySelector("[data-bank-recall-breakpoint]");
    const attestation = panel?.querySelector("[data-bank-recall-attest]");
    const feedback = panel?.querySelector("[data-bank-recall-feedback]");
    if (!panel || !changedCondition || !breakpoint || !attestation || !feedback) {
      return;
    }
    if (!attestation.checked) {
      feedback.textContent = "先确认这次是在到期后隐藏全部参考完成，再登记延迟复述。";
      return;
    }
    if (!changedCondition.value.trim()) {
      feedback.textContent = "请写清这次只改变了哪一个最小条件。";
      return;
    }
    if (!breakpoint.value) {
      feedback.textContent = "请选择条件改变后的最早失效位置；没有失效就选择最后一项。";
      return;
    }
    commitBankRecallRecord(
      panel,
      changedCondition.value.trim(),
      Number(breakpoint.value),
      feedback
    );
    return;
  }

  const copyButton = event.target.closest(".copy-code");
  if (copyButton) {
    const code = copyButton.closest("pre")?.querySelector("code");
    if (code) {
      navigator.clipboard.writeText(code.textContent).then(() => {
        copyButton.innerHTML = `<i data-lucide="check"></i>已复制`;
        refreshIcons();
        window.setTimeout(() => {
          copyButton.innerHTML = `<i data-lucide="copy"></i>复制`;
          refreshIcons();
        }, 1400);
      });
    }
    return;
  }

  const anchor = event.target.closest('a[href^="#/doc/"]');
  if (anchor && anchor.dataset.doc) {
    const path = anchor.dataset.doc;
    if (!state.manifest.docs[path]) {
      event.preventDefault();
      anchor.classList.add("missing");
    }
  }
}

function exportBankEvidence() {
  const records = readBankEvidenceStore();
  const payload = {
    schemaVersion: BANK_EVIDENCE_BACKUP_SCHEMA_VERSION,
    exportedAt: new Date().toISOString(),
    evidenceBoundary:
      "本机自述记录。密封盲测只证明页面在密封前隐藏了作者参考，不证明其他标签页、浏览器工具或纸面资料未被使用。参考核对由本人逐交接标记，不是系统判分；核对完成也不证明延迟后仍能回忆。旧版闭卷勾选记录仅为历史自述，不会自动升级。",
    records,
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], {
    type: "application/json;charset=utf-8",
  });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = `doc-study-local-evidence-${new Date().toISOString().slice(0, 10)}.json`;
  document.body.append(anchor);
  anchor.click();
  anchor.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 0);
}

function renderBankEvidenceNotice() {
  const notice = state.bankEvidenceNotice;
  if (!notice?.message) {
    return "";
  }
  const tone =
    notice.tone === "error" ? "is-error" : notice.tone === "info" ? "is-info" : "is-success";
  return `
    <p class="bank-evidence-import-notice ${tone}" data-bank-evidence-import-feedback role="${notice.tone === "error" ? "alert" : "status"}">
      ${escapeHtml(notice.message)}
    </p>
  `;
}

function parseBankEvidenceBackup(text) {
  let payload;
  try {
    payload = JSON.parse(text);
  } catch {
    throw new Error("文件不是有效的 JSON 备份。");
  }
  if (!payload || typeof payload !== "object" || Array.isArray(payload)) {
    throw new Error("备份文件的顶层结构不正确。");
  }
  if (payload.schemaVersion !== BANK_EVIDENCE_BACKUP_SCHEMA_VERSION) {
    throw new Error(`备份版本不受支持：${String(payload.schemaVersion ?? "未记录")}。`);
  }
  if (!payload.records || typeof payload.records !== "object" || Array.isArray(payload.records)) {
    throw new Error("备份文件缺少题目记录。");
  }
  const records = {};
  for (const [problemId, record] of Object.entries(payload.records)) {
    if (!/^[1-9]\d*$/.test(problemId)) {
      throw new Error(`题号 ${problemId} 不是有效编号。`);
    }
    if (!record || typeof record !== "object" || Array.isArray(record)) {
      throw new Error(`题目 ${problemId} 的记录结构不正确。`);
    }
    records[problemId] = record;
  }
  if (!Object.keys(records).length) {
    throw new Error("备份中没有可恢复的题目记录。");
  }
  return {
    records,
    exportedAt: typeof payload.exportedAt === "string" ? payload.exportedAt : "",
  };
}

async function importBankEvidenceFile(input) {
  const file = input.files?.[0];
  input.value = "";
  if (!file) {
    return;
  }
  try {
    if (file.size > BANK_EVIDENCE_IMPORT_MAX_BYTES) {
      throw new Error("备份文件超过 10 MB，未读取。");
    }
    const backup = parseBankEvidenceBackup(await file.text());
    const importedCount = Object.keys(backup.records).length;
    const localCount = Object.keys(readBankEvidenceStore()).length;
    if (
      localCount > 0 &&
      !window.confirm(
        `恢复备份会替换本机现有的 ${localCount} 道题记录，改为备份中的 ${importedCount} 道题记录。未另存的本机记录将丢失。确定继续吗？`
      )
    ) {
      state.bankEvidenceNotice = {
        tone: "info",
        message: "已取消恢复；本机记录没有变化。",
      };
      refreshCurrentBankView();
      return;
    }
    localStorage.setItem(BANK_EVIDENCE_STORAGE_KEY, JSON.stringify(backup.records));
    state.bankEvidenceNotice = {
      tone: "success",
      message: `已从备份恢复 ${importedCount} 道题的本机记录${backup.exportedAt ? `；备份导出时间 ${formatLocalEvidenceTime(backup.exportedAt)}` : ""}。`,
    };
  } catch (error) {
    state.bankEvidenceNotice = {
      tone: "error",
      message: `未能恢复备份：${error instanceof Error ? error.message : String(error)}`,
    };
  }
  refreshCurrentBankView();
}

function bankEvidenceId(problemId, stage, handoff = null) {
  return `${problemId}:${stage}${handoff ? `-${handoff}` : ""}`;
}

function readBankEvidenceStore() {
  try {
    const value = JSON.parse(localStorage.getItem(BANK_EVIDENCE_STORAGE_KEY) || "{}");
    return value && typeof value === "object" && !Array.isArray(value) ? value : {};
  } catch {
    return {};
  }
}

function readBankEvidence(problemId) {
  const store = readBankEvidenceStore();
  const record = store[String(problemId)];
  return record && typeof record === "object" ? record : {};
}

function writeBankEvidence(problemId, record) {
  const store = readBankEvidenceStore();
  store[String(problemId)] = record;
  localStorage.setItem(BANK_EVIDENCE_STORAGE_KEY, JSON.stringify(store));
}

function saveBankEvidenceText(panel, text, { announce = false } = {}) {
  const problemId = String(panel.dataset.problemId);
  const evidenceId = panel.querySelector("[data-bank-evidence-textarea]")?.dataset.evidenceId;
  if (!evidenceId) {
    return;
  }
  const record = readBankEvidence(problemId);
  record.stages = record.stages && typeof record.stages === "object" ? record.stages : {};
  record.stages[evidenceId] = {
    text,
    savedAt: new Date().toISOString(),
  };
  writeBankEvidence(problemId, record);
  const stateLabel = panel.querySelector("[data-bank-evidence-state]");
  if (stateLabel) {
    stateLabel.textContent = announce ? "已保存到本机浏览器" : "草稿已自动保存";
  }
}

function collectBlindAnswers(panel) {
  const answers = {};
  for (let handoff = 1; handoff <= HANDOFFS.length; handoff += 1) {
    const field = panel.querySelector(
      `[data-bank-blind-handoff="${handoff}"] [data-bank-blind-answer]`
    );
    answers[String(handoff)] = field?.value || "";
  }
  return answers;
}

function saveBlindDraft(panel) {
  const problemId = String(panel.dataset.problemId);
  const record = readBankEvidence(problemId);
  record.blindDraft = {
    answers: collectBlindAnswers(panel),
    savedAt: new Date().toISOString(),
  };
  writeBankEvidence(problemId, record);
}

function collectBlindComparison(panel) {
  const verdicts = {};
  const handoffEvidence = {};
  panel.querySelectorAll("[data-bank-comparison-verdict]").forEach((field) => {
    verdicts[String(field.dataset.handoffIndex)] = field.value;
  });
  panel.querySelectorAll("[data-bank-comparison-evidence]").forEach((field) => {
    handoffEvidence[String(field.dataset.handoffIndex)] = field.value;
  });
  return {
    verdicts,
    handoffEvidence,
    correction: panel.querySelector("[data-bank-comparison-correction]")?.value || "",
    probe: {
      input:
        panel.querySelector('[data-bank-comparison-probe="input"]')?.value || "",
      expected:
        panel.querySelector('[data-bank-comparison-probe="expected"]')?.value || "",
      observed:
        panel.querySelector('[data-bank-comparison-probe="observed"]')?.value || "",
      method:
        panel.querySelector('[data-bank-comparison-probe="method"]')?.value || "",
      agreement:
        panel.querySelector('[data-bank-comparison-probe="agreement"]')?.value || "",
    },
  };
}

function saveBlindComparisonDraft(panel) {
  const problemId = String(panel.dataset.problemId);
  const attemptId = String(panel.dataset.attemptId);
  if (!attemptId) {
    return;
  }
  const record = readBankEvidence(problemId);
  record.blindComparisonDrafts =
    record.blindComparisonDrafts && typeof record.blindComparisonDrafts === "object"
      ? record.blindComparisonDrafts
      : {};
  record.blindComparisonDrafts[attemptId] = {
    ...collectBlindComparison(panel),
    savedAt: new Date().toISOString(),
  };
  writeBankEvidence(problemId, record);
}

function commitBlindComparison(panel, feedback) {
  const problemId = String(panel.dataset.problemId);
  const attemptId = String(panel.dataset.attemptId);
  const comparisonDraftTimerKey = `comparison:${attemptId}`;
  window.clearTimeout(bankEvidenceSaveTimers.get(comparisonDraftTimerKey));
  bankEvidenceSaveTimers.delete(comparisonDraftTimerKey);
  const record = readBankEvidence(problemId);
  const attempt = (Array.isArray(record.blindAttempts) ? record.blindAttempts : []).find(
    (item) => item?.id === attemptId
  );
  if (!attempt || sealedClosedBookAttempt(record)?.id !== attemptId) {
    feedback.textContent = "找不到这次密封快照，不能登记核对结果。";
    return;
  }
  const comparison = collectBlindComparison(panel);
  const missingVerdicts = HANDOFFS.map((_, index) => index + 1).filter(
    (handoff) => !comparison.verdicts[String(handoff)]
  );
  if (missingVerdicts.length) {
    feedback.textContent = `还有交接 ${missingVerdicts.join("、")} 没有逐项核对。`;
    return;
  }
  const blankOverrideHandoffs = HANDOFFS.map((_, index) => index + 1).filter(
    (handoff) =>
      !String(attempt.answers?.[String(handoff)] || "").trim() &&
      comparison.verdicts[String(handoff)] !== "mismatch"
  );
  if (blankOverrideHandoffs.length) {
    feedback.textContent = `交接 ${blankOverrideHandoffs.join("、")} 在密封时是空白，只能标记“不一致或缺失”。`;
    return;
  }
  const missingEvidence = HANDOFFS.map((_, index) => index + 1).filter(
    (handoff) => !hasComparisonText(comparison.handoffEvidence[String(handoff)])
  );
  if (missingEvidence.length) {
    feedback.textContent = `交接 ${missingEvidence.join("、")} 还缺少具体的对照依据。`;
    return;
  }
  if (!comparisonCorrectionIsSpecific(comparison.correction)) {
    feedback.textContent = "写清核对后补上的最早因果；没有差异就明确写“未发现差异”。";
    return;
  }
  const missingProbeFields = [
    ["input", "最小输入或边界", 2],
    ["expected", "预期结果", 1],
    ["observed", "实际结果", 1],
  ]
    .filter(([field, , minimumLength]) =>
      !hasComparisonText(comparison.probe[field], minimumLength)
    )
    .map(([, label]) => label);
  if (missingProbeFields.length) {
    feedback.textContent = `最小输入核对还缺少：${missingProbeFields.join("、")}。`;
    return;
  }
  if (!["hand-calculation", "code-run"].includes(comparison.probe.method)) {
    feedback.textContent = "请选择最小输入是用手工演算还是运行实现核对的。";
    return;
  }
  if (!["match", "mismatch"].includes(comparison.probe.agreement)) {
    feedback.textContent = "请选择最小输入的实际结果与预期是否一致。";
    return;
  }
  const allHandoffsMatch = HANDOFFS.every(
    (_, index) => comparison.verdicts[String(index + 1)] === "match"
  );
  if (allHandoffsMatch && comparison.probe.agreement === "mismatch") {
    feedback.textContent =
      "九个交接都标成一致，但最小输入实际与预期不一致；先回去找出最早断点，不能直接保存。";
    return;
  }
  const normalizedComparison = {
    ...comparison,
    schemaVersion: BLIND_COMPARISON_SCHEMA_VERSION,
    verdicts: { ...comparison.verdicts },
    handoffEvidence: Object.fromEntries(
      HANDOFFS.map((_, index) => {
        const handoff = String(index + 1);
        return [handoff, comparison.handoffEvidence[handoff].trim()];
      })
    ),
    correction: comparison.correction.trim(),
    probe: {
      input: comparison.probe.input.trim(),
      expected: comparison.probe.expected.trim(),
      observed: comparison.probe.observed.trim(),
      method: comparison.probe.method,
      agreement: comparison.probe.agreement,
    },
  };
  if (!blindComparisonIsComplete(normalizedComparison, attempt)) {
    feedback.textContent = "核对记录还没有通过完整性检查，请补全交接依据和最小输入结果。";
    return;
  }
  const probeMethodLabel =
    normalizedComparison.probe.method === "code-run" ? "运行实现" : "手工演算";
  const probeAgreementLabel =
    normalizedComparison.probe.agreement === "match" ? "一致" : "不一致";
  const counterexample = [
    `输入或边界：${normalizedComparison.probe.input}`,
    `预期：${normalizedComparison.probe.expected}`,
    `实际：${normalizedComparison.probe.observed}`,
    `方式：${probeMethodLabel}`,
    `实际与预期：${probeAgreementLabel}`,
  ].join("\n");
  const earliestMismatchHandoff =
    HANDOFFS.map((_, index) => index + 1).find(
      (handoff) => normalizedComparison.verdicts[String(handoff)] !== "match"
    ) || 0;
  const correctnessBreakpoint = earliestMismatchHandoff
    ? bankStageForHandoff(earliestMismatchHandoff)
    : 0;
  record.blindComparisons = Array.isArray(record.blindComparisons)
    ? record.blindComparisons
    : [];
  record.blindComparisons = record.blindComparisons.filter(
    (item) => item?.attemptId !== attemptId
  );
  record.blindComparisons.push({
    schemaVersion: BLIND_COMPARISON_SCHEMA_VERSION,
    attemptId,
    checkedAt: new Date().toISOString(),
    verdicts: normalizedComparison.verdicts,
    handoffEvidence: normalizedComparison.handoffEvidence,
    probe: normalizedComparison.probe,
    earliestMismatchHandoff,
    correctnessBreakpoint,
    correction: normalizedComparison.correction,
    counterexample,
    evidenceBoundary:
      "本机自述；已逐交接记录对照依据，并记录一次最小输入的预期、实际和核对方式。未自动判分，也不能证明没有查看其他资料。",
  });
  record.closedBook = {
    ...(record.closedBook || {}),
    status: "checked",
    breakpoint: Number.parseInt(attempt.breakpoint, 10),
    correctnessBreakpoint,
    recordedAt: attempt.recordedAt,
    checkedAt: new Date().toISOString(),
    evidenceSource: "sealed-blind-attempt",
    attemptId,
  };
  if (record.blindComparisonDrafts && typeof record.blindComparisonDrafts === "object") {
    delete record.blindComparisonDrafts[attemptId];
  }
  writeBankEvidence(problemId, record);
  feedback.textContent =
    correctnessBreakpoint === 0
      ? "已保存逐交接核对结果；未发现不一致，但仍要等待到期后的隐藏资料复述。"
      : `已保存逐交接核对结果；最早不一致映射到阶段 ${correctnessBreakpoint}。`;
  window.setTimeout(refreshCurrentBankView, 180);
}

function commitBlindAttempt(panel, feedback) {
  const problemId = String(panel.dataset.problemId);
  const blindDraftTimerKey = `blind:${problemId}`;
  window.clearTimeout(bankEvidenceSaveTimers.get(blindDraftTimerKey));
  bankEvidenceSaveTimers.delete(blindDraftTimerKey);
  const record = readBankEvidence(problemId);
  const answers = collectBlindAnswers(panel);
  const earliestBlankHandoff =
    HANDOFFS.map((_, index) => index + 1).find(
      (handoff) => !String(answers[String(handoff)] || "").trim()
    ) || 0;
  const breakpoint = earliestBlankHandoff
    ? bankStageForHandoff(earliestBlankHandoff)
    : 0;
  const recordedAt = new Date().toISOString();
  const attemptId =
    typeof window.crypto?.randomUUID === "function"
      ? window.crypto.randomUUID()
      : `blind-${Date.now()}-${Math.random().toString(16).slice(2)}`;
  record.blindAttempts = Array.isArray(record.blindAttempts) ? record.blindAttempts : [];
  record.blindAttempts.push({
    id: attemptId,
    mode: "blind",
    recordedAt,
    breakpoint,
    earliestBlankHandoff,
    answers,
    sealedBeforeReference: true,
    evidenceBoundary: "本机自述；页面级隐藏边界，不自动判分",
  });
  record.closedBook = {
    status: "sealed",
    breakpoint,
    recordedAt,
    evidenceSource: "sealed-blind-attempt",
    attemptId,
  };
  delete record.blindDraft;
  writeBankEvidence(problemId, record);
  feedback.textContent =
    breakpoint === 0
      ? "九栏已密封；没有空白只说明有文字，不代表推导正确。正在显示参考入口。"
      : `已密封；最早空白是交接 ${earliestBlankHandoff}，映射到阶段 ${breakpoint}。正在显示参考入口。`;
  const sealedHash = bankHref({
    view: "analysis",
    group: state.bankGroup,
    q: state.bankQuery,
    difficulty: state.bankDifficulty,
    id: problemId,
    stage: 1,
    mode: "blind",
  });
  window.setTimeout(() => {
    if (window.location.hash !== sealedHash) {
      window.history.replaceState(null, "", sealedHash);
    }
    refreshCurrentBankView();
  }, 180);
}

function commitBankRecallRecord(panel, changedCondition, breakpoint, feedback) {
  const problemId = String(panel.dataset.problemId);
  const record = readBankEvidence(problemId);
  const sealedAttempt = sealedClosedBookAttempt(record);
  const comparison = blindComparisonForAttempt(record, sealedAttempt);
  const schedule = bankRecallSchedule(record);
  if (!schedule) {
    feedback.textContent =
      sealedAttempt && !comparison
        ? "这次盲测还没有逐交接核对参考；先保存核对结果，再登记延迟复述。"
        : sealedAttempt && !blindComparisonIsComplete(comparison, sealedAttempt)
          ? "核对记录缺少逐项依据或完整的最小输入结果，不能登记延迟复述。"
        : record.closedBook?.status === "complete" && !sealedAttempt
          ? "旧版闭卷自述不会自动升级成密封盲测，不能据此登记延迟复述。"
          : "缺少密封盲测记录，不能登记延迟复述。";
    return;
  }
  if (!sealedAttempt) {
    feedback.textContent = "缺少可追溯的密封盲测快照，不能登记延迟复述。";
    return;
  }
  if (!schedule.isDue) {
    feedback.textContent = `最早 ${formatLocalEvidenceTime(schedule.dueAt)} 回访，现在登记会破坏延迟提取。`;
    return;
  }
  const recordedAt = new Date().toISOString();
  record.recalls = Array.isArray(record.recalls) ? record.recalls : [];
  record.recalls.push({
    recallSchemaVersion: BANK_RECALL_SCHEMA_VERSION,
    status: "complete",
    recordedAt,
    intervalDays: schedule.intervalDays,
    changedCondition,
    breakpoint,
    evidenceSource: "sealed-blind-attempt",
    attemptId: sealedAttempt.id,
  });
  writeBankEvidence(problemId, record);
  const badge = panel.querySelector("[data-bank-recall-state]");
  if (badge) {
    const validRecallCount = record.recalls.filter(
      (recall) =>
        recall?.attemptId === sealedAttempt.id &&
        recall.recallSchemaVersion === BANK_RECALL_SCHEMA_VERSION
    ).length;
    badge.textContent = `已登记 ${validRecallCount} 次延迟复述`;
    badge.classList.add("is-recorded");
  }
  const attestation = panel.querySelector("[data-bank-recall-attest]");
  if (attestation) {
    attestation.checked = false;
  }
  feedback.textContent = "已保存本次延迟复述；下一次最早回访时间按本次断点重新计算。";
  window.setTimeout(refreshCurrentBankView, 180);
}

function refreshCurrentBankView() {
  const hash = window.location.hash;
  if (!hash.startsWith("#/bank")) {
    return;
  }
  const query = new URLSearchParams(hash.split("?")[1] || "");
  const scrollPosition = window.scrollY;
  renderFactBank(query).then(() => {
    window.scrollTo({ top: scrollPosition, behavior: "auto" });
  });
}

function addCopyButtons(container) {
  container.querySelectorAll("pre").forEach((pre) => {
    if (pre.querySelector(".copy-code")) {
      return;
    }
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy-code";
    button.innerHTML = `<i data-lucide="copy"></i>复制`;
    pre.append(button);
  });
}

function buildDocumentIndex(docs) {
  const paths = new Set(Object.keys(docs));
  const byBasename = new Map();
  for (const path of paths) {
    const filename = path.split("/").pop();
    const stem = filename.replace(/\.md$/i, "");
    for (const key of new Set([filename, stem])) {
      const matches = byBasename.get(key) || [];
      matches.push(path);
      byBasename.set(key, matches);
    }
  }
  return { paths, byBasename };
}

function transformWikiLinks(markdown, currentPath) {
  const lines = markdown.split("\n");
  const output = [];
  let fence = null;

  for (const line of lines) {
    const fenceMatch = line.match(/^\s*(```+|~~~+)/);
    if (fenceMatch) {
      const marker = fenceMatch[1][0];
      if (!fence) {
        fence = marker;
      } else if (marker === fence) {
        fence = null;
      }
      output.push(line);
      continue;
    }
    if (fence) {
      output.push(line);
      continue;
    }
    const segments = line.split(/(`+[^`]*`+)/g);
    output.push(
      segments
        .map((segment) =>
          segment.startsWith("`")
            ? segment
            : segment.replace(/\[\[([^\[\]]+)\]\]/g, (match, raw) => wikiLinkReplacer(match, raw, currentPath))
        )
        .join("")
    );
  }
  return output.join("\n");
}

function wikiLinkReplacer(_match, raw, currentPath) {
  const [rawTarget, rawLabel] = raw.split("|", 2);
  const [targetPart, anchor = ""] = rawTarget.split("#", 2);
  const label = (rawLabel || rawTarget).trim();
  if (/^[a-z]+:/i.test(targetPart)) {
    return `<a href="${escapeAttribute(targetPart)}" rel="noreferrer" target="_blank">${escapeHtml(label)}</a>`;
  }
  const target = resolveDocumentPath(targetPart, currentPath);
  if (target) {
    const href = docHref(target, anchor);
    return `<a class="wiki-link" href="${escapeAttribute(href)}" data-doc="${escapeAttribute(target)}">${escapeHtml(label)}</a>`;
  }
  const attachment = resolveRelativePath(currentPath, targetPart.trim().replaceAll("\\", "/"));
  if (/\.(json|txt|csv|sh|py|ps1|base)$/i.test(attachment)) {
    return `<a class="wiki-link" href="content/${escapeAttribute(encodePath(attachment))}">${escapeHtml(label)}</a>`;
  }
  return `<span class="wiki-link missing" title="未找到 ${escapeAttribute(targetPart)}">${escapeHtml(label)}</span>`;
}

function resolveDocumentPath(target, currentPath) {
  const index = state.linkIndex;
  if (!target) {
    return currentPath;
  }
  if (!index) {
    return null;
  }

  const cleaned = target.trim().replaceAll("\\", "/");
  const candidates = [
    resolveRelativePath(currentPath, cleaned),
    cleaned.replace(/^\/+/, ""),
  ];
  for (const candidate of candidates) {
    for (const variant of documentPathVariants(normalizeSourcePath(candidate))) {
      if (index.paths.has(variant)) {
        return variant;
      }
    }
  }

  const rootTarget = cleaned.replace(/^\.?\//, "");
  const suffixKeys = documentPathVariants(rootTarget);
  for (const suffix of suffixKeys) {
    const matches = [...index.paths].filter((path) => path.endsWith(`/${suffix}`));
    if (matches.length === 1) {
      return matches[0];
    }
  }

  const basename = rootTarget.split("/").pop();
  const matches = index.byBasename.get(basename) || index.byBasename.get(basename.replace(/\.md$/i, "")) || [];
  return matches.length === 1 ? matches[0] : null;
}

function normalizeSourcePath(value) {
  return value.replace(/^学习文库\/算法学习\//, "");
}

function documentPathVariants(value) {
  const normalized = value.replace(/^\.\//, "");
  if (!normalized) {
    return [];
  }
  return /\.[a-z0-9]+$/i.test(normalized) ? [normalized] : [normalized, `${normalized}.md`];
}

function postprocessLinks(container, currentPath) {
  container.querySelectorAll("a[href]").forEach((anchor) => {
    const original = anchor.getAttribute("href");
    if (!original || original.startsWith("#") || /^[a-z]+:/i.test(original)) {
      anchor.setAttribute("rel", "noreferrer");
      return;
    }
    const [pathPart, hashPart = ""] = original.split("#", 2);
    const resolved = resolveRelativePath(currentPath, decodeURI(pathPart));
    if (/\.md$/i.test(resolved)) {
      anchor.setAttribute("href", docHref(resolved, hashPart));
      anchor.dataset.doc = resolved;
      return;
    }
    if (resolved) {
      anchor.setAttribute("href", `content/${encodePath(resolved)}${hashPart ? `#${hashPart}` : ""}`);
    }
  });
}

function resolveRelativePath(currentPath, target) {
  if (!target) {
    return currentPath;
  }
  if (target.startsWith("/")) {
    return target.replace(/^\/+/, "");
  }
  const base = currentPath.split("/").slice(0, -1);
  const segments = target.split("/");
  for (const segment of segments) {
    if (!segment || segment === ".") {
      continue;
    }
    if (segment === "..") {
      base.pop();
    } else {
      base.push(segment);
    }
  }
  return base.join("/");
}

function scrollToRequestedAnchor(anchor) {
  window.scrollTo({ top: 0, behavior: "auto" });
  if (!anchor) {
    return;
  }
  const target = document.getElementById(anchor) || document.getElementById(slugify(anchor));
  if (target) {
    target.scrollIntoView({ block: "start" });
    return;
  }
  const normalizedAnchor = normalizeText(anchor);
  const matchingHeading = Array.from(
    elements.content.querySelectorAll(".markdown-body h1, .markdown-body h2, .markdown-body h3, .markdown-body h4")
  ).find((heading) => {
    const copy = heading.cloneNode(true);
    copy.querySelector(".heading-anchor")?.remove();
    return normalizeText(copy.textContent) === normalizedAnchor;
  });
  matchingHeading?.scrollIntoView({ block: "start" });
}

function openSearch() {
  elements.searchOverlay.hidden = false;
  document.body.classList.add("search-open");
  elements.searchInput.value = "";
  state.searchResults = [];
  state.activeSearchIndex = -1;
  renderSearchResults();
  elements.searchInput.focus();
  loadSearchIndex();
}

function closeSearch() {
  elements.searchOverlay.hidden = true;
  document.body.classList.remove("search-open");
}

async function loadSearchIndex() {
  if (state.searchIndex) {
    return;
  }
  if (!state.searchPromise) {
    elements.searchMeta.textContent = "正在建立全文索引...";
    const revision = encodeURIComponent(state.manifest.revision || "local");
    state.searchPromise = fetch(`assets/search.json?v=${revision}`, { cache: "no-cache" })
      .then((response) => {
        if (!response.ok) {
          throw new Error(`搜索索引读取失败：HTTP ${response.status}`);
        }
        return response.json();
      })
      .then((index) => {
        state.searchIndex = index;
        elements.searchMeta.textContent = `已索引 ${index.length} 篇文档`;
        return index;
      })
      .catch((error) => {
        state.searchPromise = null;
        elements.searchMeta.textContent = error.message;
        throw error;
      });
  }
  await state.searchPromise;
}

async function handleSearchInput() {
  const query = elements.searchInput.value.trim();
  if (!query) {
    state.searchResults = [];
    state.activeSearchIndex = -1;
    renderSearchResults();
    return;
  }
  try {
    await loadSearchIndex();
    state.searchResults = searchDocuments(query).slice(0, 24);
    state.activeSearchIndex = state.searchResults.length ? 0 : -1;
    renderSearchResults(query);
  } catch {
    state.searchResults = [];
    renderSearchResults(query);
  }
}

function searchDocuments(query) {
  const terms = normalizeText(query).split(/\s+/).filter(Boolean);
  if (!terms.length || !state.searchIndex) {
    return [];
  }
  const results = [];
  for (const doc of state.searchIndex) {
    const title = normalizeText(doc.title);
    const topic = normalizeText(doc.topic);
    const category = normalizeText(doc.category);
    const headings = normalizeText((doc.headings || []).join(" "));
    const text = normalizeText(doc.text);
    let score = 0;
    let matched = true;
    for (const term of terms) {
      const inTitle = title.includes(term);
      const inTopic = topic.includes(term);
      const inCategory = category.includes(term);
      const inHeadings = headings.includes(term);
      const inText = text.includes(term);
      if (!inTitle && !inTopic && !inCategory && !inHeadings && !inText) {
        matched = false;
        break;
      }
      if (inTitle) score += 120;
      if (inTopic) score += 72;
      if (inCategory) score += 24;
      if (inHeadings) score += 32;
      if (inText) score += 10;
    }
    if (matched) {
      results.push({ ...doc, score });
    }
  }
  return results.sort((left, right) => right.score - left.score || left.title.localeCompare(right.title, "zh-CN"));
}

function renderSearchResults(query = "") {
  if (!state.searchResults.length) {
    elements.searchResults.innerHTML = `
      <div class="search-empty">
        <i data-lucide="${query ? "search-x" : "command"}"></i>
        <p>${query ? "没有找到匹配内容，尝试更短的题目名、模型名或 Java API。" : "可搜索题目名称、知识模型、Java API 和标题。"}</p>
      </div>
    `;
    refreshIcons();
    return;
  }

  elements.searchResults.innerHTML = state.searchResults
    .map((doc, index) => {
      const snippet = buildSnippet(doc, query);
      return `
        <a class="search-result ${index === state.activeSearchIndex ? "active" : ""}" href="${searchResultHref(doc)}" data-result-index="${index}">
          <span class="search-result-main">
            <span class="search-result-title">${highlightText(doc.title, query)}</span>
            <span class="search-result-snippet">${snippet}</span>
            <span class="search-result-meta">
              <span>${escapeHtml(doc.category)}</span>
              ${doc.topic ? `<span>${escapeHtml(doc.topic)}</span>` : ""}
            </span>
          </span>
          <i data-lucide="corner-down-left"></i>
        </a>
      `;
    })
    .join("");
  refreshIcons();

  elements.searchResults.querySelectorAll(".search-result").forEach((result) => {
    result.addEventListener("mouseenter", () => {
      state.activeSearchIndex = Number(result.dataset.resultIndex);
      updateActiveSearchResult();
    });
    result.addEventListener("click", closeSearch);
  });
}

function buildSnippet(doc, query) {
  const text = doc.text || "";
  const normalized = normalizeText(text);
  const term = normalizeText(query).split(/\s+/).find(Boolean);
  let start = term ? normalized.indexOf(term) : -1;
  if (start < 0) {
    start = 0;
  }
  const from = Math.max(0, start - 70);
  const to = Math.min(text.length, start + 190);
  const prefix = from > 0 ? "..." : "";
  const suffix = to < text.length ? "..." : "";
  return `${prefix}${highlightText(text.slice(from, to), query)}${suffix}`;
}

function highlightText(text, query) {
  const escaped = escapeHtml(text);
  const terms = query
    .trim()
    .split(/\s+/)
    .filter(Boolean)
    .sort((left, right) => right.length - left.length);
  if (!terms.length) {
    return escaped;
  }
  const pattern = terms.map(escapeRegExp).join("|");
  return escaped.replace(new RegExp(`(${pattern})`, "gi"), "<mark>$1</mark>");
}

function updateActiveSearchResult() {
  elements.searchResults.querySelectorAll(".search-result").forEach((result) => {
    result.classList.toggle("active", Number(result.dataset.resultIndex) === state.activeSearchIndex);
  });
  const active = elements.searchResults.querySelector(".search-result.active");
  active?.scrollIntoView({ block: "nearest" });
}

function handleGlobalKeydown(event) {
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    openSearch();
    return;
  }
  if (event.key === "/" && !isTypingTarget(event.target)) {
    event.preventDefault();
    openSearch();
    return;
  }
  if (event.key === "Escape") {
    closeSearch();
    toggleSidebar(false);
    return;
  }
  if (elements.searchOverlay.hidden || !state.searchResults.length) {
    return;
  }
  if (event.key === "ArrowDown") {
    event.preventDefault();
    state.activeSearchIndex = Math.min(state.activeSearchIndex + 1, state.searchResults.length - 1);
    updateActiveSearchResult();
  } else if (event.key === "ArrowUp") {
    event.preventDefault();
    state.activeSearchIndex = Math.max(state.activeSearchIndex - 1, 0);
    updateActiveSearchResult();
  } else if (event.key === "Enter" && state.activeSearchIndex >= 0) {
    event.preventDefault();
    window.location.hash = searchResultHref(state.searchResults[state.activeSearchIndex]).slice(1);
    closeSearch();
  }
}

function searchResultHref(doc) {
  return doc.href || docHref(doc.path);
}

function isTypingTarget(target) {
  return target instanceof HTMLInputElement || target instanceof HTMLTextAreaElement || target?.isContentEditable;
}

function toggleSidebar(open) {
  document.body.classList.toggle("sidebar-open", open);
  elements.sidebarToggle.setAttribute("aria-expanded", String(open));
}

function closeSidebarOnDesktop() {
  if (window.innerWidth > 920) {
    toggleSidebar(false);
  }
}

function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  localStorage.setItem("algorithm-site-theme", theme);
  const isDark = theme === "dark";
  elements.themeToggle.innerHTML = `<i data-lucide="${isDark ? "sun" : "moon"}"></i>`;
  elements.themeToggle.setAttribute("aria-label", isDark ? "切换浅色模式" : "切换深色模式");
  document.querySelector('meta[name="theme-color"]')?.setAttribute("content", isDark ? "#11161a" : "#f4f6f8");
  refreshIcons();
}

function readTheme() {
  const stored = localStorage.getItem("algorithm-site-theme");
  if (stored === "light" || stored === "dark") {
    return stored;
  }
  return window.matchMedia?.("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function toggleTheme() {
  setTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
}

function rememberDocument(path) {
  state.lastOpened = [path, ...state.lastOpened.filter((item) => item !== path)].slice(0, 8);
  localStorage.setItem("algorithm-site-recent", JSON.stringify(state.lastOpened));
}

function readLastOpened() {
  try {
    const value = JSON.parse(localStorage.getItem("algorithm-site-recent") || "[]");
    return Array.isArray(value) ? value : [];
  } catch {
    return [];
  }
}

function renderNotFound(path) {
  elements.content.innerHTML = `
    <div class="error-state">
      <i data-lucide="file-question"></i>
      <h1>没有找到这篇文档</h1>
      <p>${escapeHtml(path)} 不在当前导航清单中，可能已被合并、移动或改名。</p>
      <a class="primary-button" href="#/"><i data-lucide="house"></i>返回学习首页</a>
    </div>
  `;
  elements.tocPanel.hidden = true;
  document.title = `文档不存在 · ${state.manifest.title}`;
  refreshIcons();
}

function renderDocumentError(error, path) {
  elements.content.innerHTML = `
    <div class="error-state">
      <i data-lucide="circle-alert"></i>
      <h1>文档暂时无法打开</h1>
      <p>${escapeHtml(error.message)}</p>
      <p>${escapeHtml(path)}</p>
      <button class="secondary-button" type="button" onclick="window.location.reload()">
        <i data-lucide="refresh-cw"></i>重新加载
      </button>
    </div>
  `;
  elements.tocPanel.hidden = true;
  refreshIcons();
}

function renderFatalError(error) {
  elements.content.innerHTML = `
    <div class="error-state">
      <i data-lucide="circle-alert"></i>
      <h1>站点初始化失败</h1>
      <p>${escapeHtml(error.message)}</p>
      <p>请确认已运行 <code>python3 site/build.py</code> 并生成 <code>_site/assets/manifest.json</code>。</p>
    </div>
  `;
  elements.sidebarNav.innerHTML = "";
  refreshIcons();
}

function loadingMarkup(label) {
  return `<div class="page-loading"><span class="spinner"></span><p>${escapeHtml(label)}</p></div>`;
}

function stripFrontmatter(markdown) {
  if (!markdown.startsWith("---")) {
    return markdown;
  }
  const match = markdown.match(/^---\s*\n[\s\S]*?\n---\s*\n?/);
  return match ? markdown.slice(match[0].length) : markdown;
}

function slugify(text) {
  return text
    .trim()
    .toLowerCase()
    .replace(/[`*_~[\](){}<>#!?,.;:'"“”‘’、，。！？：；（）【】《》]/g, "")
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .replace(/^-|-$/g, "");
}

function normalizeText(value) {
  return String(value || "").toLowerCase().replace(/\s+/g, " ").trim();
}

function encodePath(path) {
  return path.split("/").map((part) => encodeURIComponent(part)).join("/");
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function escapeAttribute(value) {
  return escapeHtml(value).replaceAll("`", "&#096;");
}

function escapeRegExp(value) {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function cssEscape(value) {
  if (window.CSS?.escape) {
    return window.CSS.escape(value);
  }
  return String(value).replace(/["\\]/g, "\\$&");
}

function refreshIcons() {
  if (window.lucide) {
    window.lucide.createIcons({
      attrs: {
        "aria-hidden": "true",
      },
    });
  }
}
