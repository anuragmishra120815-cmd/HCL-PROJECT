
-- Derive time of day from elapsed seconds
-- Assumption: dataset starts at midnight

SELECT
    transaction_id,
    time_seconds,
    MOD(time_seconds, 86400) AS seconds_in_day,

    CASE
        WHEN MOD(time_seconds, 86400) < 300
        THEN 'MIDNIGHT WINDOW'
        ELSE 'NORMAL'
    END AS time_category,

    amount,
    class

FROM creditcard_transactions
ORDER BY time_seconds;
