class Trie {

    /** 每个节点：26 个孩子槽位 + 一个「是否成词」的标记 */
    private static class TrieNode {
        TrieNode[] children = new TrieNode[26];
        boolean isWordEnd = false;
    }

    private final TrieNode root;

    public Trie() {
        root = new TrieNode();
    }

    public void insert(String word) {
        TrieNode current = root;

        for (int i = 0; i < word.length(); i++) {
            int index = word.charAt(i) - 'a';

            // 这条边还不存在，就建一个新节点挂上去
            if (current.children[index] == null) {
                current.children[index] = new TrieNode();
            }
            current = current.children[index];
        }

        // 走完最后一个字符，标记这里是一个完整单词的结尾
        current.isWordEnd = true;
    }

    public boolean search(String word) {
        TrieNode node = walkDown(word);
        // 必须走到节点，并且该节点标记为词尾，才算存在
        return node != null && node.isWordEnd;
    }

    public boolean startsWith(String prefix) {
        // 只要能走完前缀的每个字符，就说明存在这个前缀
        return walkDown(prefix) != null;
    }

    /** 沿字符串往下走，任何一步走不通就返回 null */
    private TrieNode walkDown(String text) {
        TrieNode current = root;

        for (int i = 0; i < text.length(); i++) {
            int index = text.charAt(i) - 'a';
            if (current.children[index] == null) {
                return null;
            }
            current = current.children[index];
        }

        return current;
    }
}