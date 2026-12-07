class Solution {
public:
    int diagonalSum(vector<vector<int>>& mat) {
        int n = mat.size();
        int ps = 0, os = 0;
        for(int i = 0; i < n; i++){
            ps += mat[i][i];
            os += mat[i][n - 1 - i];
        }
        int dsum;
        dsum = (n & 1) ? ps + os - mat[n / 2][n / 2] : ps + os;
        return dsum;
    }
};