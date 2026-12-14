
-- Identify exact duplicate transactions

SELECT *
FROM (
    SELECT
        transaction_id,
        time_seconds,
        amount,
        class,

        ROW_NUMBER() OVER (
            PARTITION BY
                time_seconds,
                v1, v2, v3, v4, v5, v6, v7,
                v8, v9, v10, v11, v12, v13,
                v14, v15, v16, v17, v18, v19,
                v20, v21, v22, v23, v24, v25,
                v26, v27, v28, amount, class
            ORDER BY transaction_id
        ) AS duplicate_rank

    FROM creditcard_transactions
)
WHERE duplicate_rank > 1;
