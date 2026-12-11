import java.util.LinkedHashMap;
import java.util.Map;

// 直接继承 LinkedHashMap：它内部已经是「哈希表 + 双向链表」
class LRUCache extends LinkedHashMap<Integer, Integer> {

    // 容量存成字段，removeEldestEntry 里要用
    private final int maxCapacity;

    public LRUCache(int capacity) {
        // 三个参数：初始容量、负载因子、accessOrder
        // accessOrder 传 true：每次 get/put 都把该 key 挪到链表尾部，于是「表头」就是最久没用的
        super(capacity, 0.75f, true);
        this.maxCapacity = capacity;
    }

    public int get(int key) {
        // 必须走 super.get：只有它才会顺手把该节点挪到表尾
        Integer value = super.get(key);
        if (value == null) {
            return -1;
        }
        return value;
    }

    public void put(int key, int value) {
        // 直接放：key 已存在就覆盖并挪到表尾；新 key 超容量时由下面的回调负责删表头
        super.put(key, value);
    }

    @Override
    protected boolean removeEldestEntry(Map.Entry<Integer, Integer> eldest) {
        // 插入完成后被回调：一旦超过容量就返回 true，让 LinkedHashMap 删掉表头那条
        return size() > maxCapacity;
    }
}