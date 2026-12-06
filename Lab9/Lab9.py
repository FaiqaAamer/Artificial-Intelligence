import math

# ---------------- MINIMAX ----------------
def minimax(depth, node_index, maximizing_player, values, max_depth):

    if depth == max_depth:
        return values[node_index]

    if maximizing_player:
        return max(
            minimax(depth + 1, node_index * 2, False, values, max_depth),
            minimax(depth + 1, node_index * 2 + 1, False, values, max_depth)
        )
    else:
        return min(
            minimax(depth + 1, node_index * 2, True, values, max_depth),
            minimax(depth + 1, node_index * 2 + 1, True, values, max_depth)
        )

# ---------------- ALPHA-BETA PRUNING ----------------
def alpha_beta(depth, node_index, maximizing_player,
               values, alpha, beta, max_depth):

    if depth == max_depth:
        return values[node_index]

    if maximizing_player:
        best = -math.inf

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node_index * 2 + i,
                False,
                values,
                alpha,
                beta,
                max_depth
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = math.inf

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node_index * 2 + i,
                True,
                values,
                alpha,
                beta,
                max_depth
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


# ====================================================
# QUESTION 1: MINIMAX TREE FROM LAB
# Leaves: -1, 4, 2, 6, -3, -5, 0, 7
# Expected Result = 4
# ====================================================

minimax_values = [-1, 4, 2, 6, -3, -5, 0, 7]

minimax_result = minimax(
    0, 0, True, minimax_values, 3
)

print("MINIMAX RESULT =", minimax_result)

# ====================================================
# QUESTION 2: ALPHA-BETA TREE FROM LAB
# Leaves: 3, 5, 6, 9, 1, 2, 0, -1
# Expected Result = 5
# ====================================================

alphabeta_values = [3, 5, 6, 9, 1, 2, 0, -1]

alphabeta_result = alpha_beta(
    0,
    0,
    True,
    alphabeta_values,
    -math.inf,
    math.inf,
    3
)

print("ALPHA-BETA RESULT =", alphabeta_result)