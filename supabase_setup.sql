-- 建立 number_logs 資料表
CREATE TABLE IF NOT EXISTS number_logs (
    id BIGINT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    value INTEGER NOT NULL,
    status TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 建立索引以優化查詢
CREATE INDEX IF NOT EXISTS idx_number_logs_created_at ON number_logs (created_at DESC);
