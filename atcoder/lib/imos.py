# 長方形への範囲加算（いもす法）
def imos_add_2d(A, u, l, d, r, x=1):
    A[u][l] += x
    A[u][r + 1] -= x
    A[d + 1][l] -= x
    A[d + 1][r + 1] += x


# 2次元累積和の構築
def build_cumsum_2d(A, H, W):
    # 横方向
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            A[i][j] += A[i][j - 1]

    # 縦方向
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            A[i][j] += A[i - 1][j]


# 長方形の区間和
def rect_sum_2d(A, u, l, d, r):
    return A[d][r] - A[u - 1][r] - A[d][l - 1] + A[u - 1][l - 1]
