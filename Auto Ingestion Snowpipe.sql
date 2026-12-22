1. The source system generates a new file.
2. The file lands in ADLS Gen2.
3. Azure Event Grid detects the new file.
4. Event Grid sends a notification to Azure Queue Storage.
5. Snowflake receives the notification through its configured notification integration.
6. Snowpipe identifies the new file and executes its configured COPY statement.
7. Records are loaded into the Bronze table.


#SnowPipe Creation for AutoIngestion from ADLS

CREATE OR REPLACE PIPE TRADE_EVENTS_PIPE
AUTO_INGEST = TRUE
INTEGRATION = 'AZURE_NOTIFICATION_INTEGRATION'
AS
COPY INTO TRADE_RAW
(
    TRADE_ID,
    CLIENT_ID,
    PRODUCT_ID,
    COUNTERPARTY_ID,
    TRADE_DATE,
    TRADE_STATUS,
    QUANTITY,
    PRICE,
    CURRENCY,
    LAST_UPDATED,
    SOURCE_FILE,
    INGESTION_TIMESTAMP
)
FROM (
    SELECT
        $1, $2, $3, $4, $5,
        $6, $7, $8, $9, $10,
        METADATA$FILENAME,
        CURRENT_TIMESTAMP()::TIMESTAMP_NTZ
    FROM @TRADE_EVENTS_STAGE
)
FILE_FORMAT = (FORMAT_NAME = CSV_FORMAT);


SHOW PIPES;


SELECT SYSTEM$PIPE_STATUS(
    'TRADE_LIFECYCLE_DB.BRONZE.TRADE_EVENTS_PIPE'
);
