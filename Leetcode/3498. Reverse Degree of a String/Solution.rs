impl Solution {
    pub fn reverse_degree(s: String) -> i32 {
        let mut result = 0;
        let s = format!("a{}", s);
        for (i, ch) in s.chars().enumerate() {
            result += (123 - ch as i32) * i as i32;
        }
        result
    }
}