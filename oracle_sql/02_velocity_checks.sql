
-- Transaction velocity check
-- Count transactions within the previous 5 minutes

SELECT
    transaction_id,
    time_seconds,
    amount,
    class,

    COUNT(*) OVER (
        ORDER BY time_seconds
        RANGE BETWEEN 300 PRECEDING AND CURRENT ROW
    ) AS transactions_last_5_min

FROM creditcard_transactions
ORDER BY time_seconds;
