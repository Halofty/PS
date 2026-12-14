impl Solution {
    pub fn result_array(nums: Vec<i32>, k: i32) -> Vec<i64> {
        let mut ans = vec![0; k as usize];
        let mut f = vec![0; k as usize];
        for x in nums {
            let mut g = vec![0; k as usize];
            for (r, &cnt) in f.iter().enumerate() {
                g[(r * x as usize) % k as usize] += cnt;
            }
            g[x as usize % k as usize] += 1;
            for (r, &cnt) in g.iter().enumerate() {
                ans[r] += cnt;
            }
            f = g;
        }
        ans
    }
}