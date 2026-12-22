USE ROLE ACCOUNTADMIN;


#Step 1: Create a cloud storage integration in Snowflake¶


CREATE OR REPLACE STORAGE INTEGRATION
    AZURE_TRADE_INTEGRATION
    TYPE = EXTERNAL_STAGE
    STORAGE_PROVIDER = AZURE
    ENABLED = TRUE
    AZURE_TENANT_ID = '<YOUR_AZURE_TENANT_ID>'
    STORAGE_ALLOWED_LOCATIONS = (
        'azure://tradelifecycledata.blob.core.windows.net/trade-lifecycle-landing/'
    );


CREATE STORAGE INTEGRATION <integration_name>
  TYPE = EXTERNAL_STAGE
  STORAGE_PROVIDER = 'AZURE'
  ENABLED = TRUE
  AZURE_TENANT_ID = '<tenant_id>'
  STORAGE_ALLOWED_LOCATIONS = ('azure://<account>.blob.core.windows.net/<container>/<path>/', 'azure://<account>.blob.core.windows.net/<container>/<path>/')
  [ STORAGE_BLOCKED_LOCATIONS = ('azure://<account>.blob.core.windows.net/<container>/<path>/', 'azure://<account>.blob.core.windows.net/<container>/<path>/') ]


CREATE STORAGE INTEGRATION azure_int
  TYPE = EXTERNAL_STAGE
  STORAGE_PROVIDER = 'AZURE'
  ENABLED = TRUE
  AZURE_TENANT_ID = 'a123b4c5-1234-123a-a12b-1a23b45678c9'
  STORAGE_ALLOWED_LOCATIONS = ('azure://myaccount.blob.core.windows.net/mycontainer1/mypath1/', 'azure://myaccount.blob.core.windows.net/mycontainer2/mypath2/')
  STORAGE_BLOCKED_LOCATIONS = ('azure://myaccount.blob.core.windows.net/mycontainer1/mypath1/sensitivedata/', 'azure://myaccount.blob.core.windows.net/mycontainer2/mypath2/sensitivedata/');

#step 2: Grant Snowflake Access to the Storage Locations

DESC INTEGRATION AZURE_TRADE_INTEGRATION;


Look for these properties:
- AZURE_CONSENT_URL
- AZURE_MULTI_TENANT_APP_NAME
- AZURE_TENANT_ID
6.3 Grant Azure permissions
After creating the integration:
1. Open the AZURE_CONSENT_URL returned by Snowflake.
2. Approve the application consent in Microsoft Entra ID, subject to your organization's permissions.
3. Locate the generated Snowflake application/service principal in Azure.
4. Open your storage account's Access Control (IAM).
5. Assign the Storage Blob Data Reader role to the Snowflake service principal at the appropriate container or storage scope.



6.4 Validate the integration
Back in Snowflake:
SELECT SYSTEM$VALIDATE_STORAGE_INTEGRATION(
    'AZURE_TRADE_INTEGRATION'
);

#7. Create Snowflake external stages

CREATE OR REPLACE STAGE TRADE_EVENTS_STAGE
    URL = 'azure://tradelifecycledata.blob.core.windows.net/trade-lifecycle-landing/landing/trade_events/'
    STORAGE_INTEGRATION = AZURE_TRADE_INTEGRATION;

CREATE OR REPLACE STAGE CLIENT_STAGE
    URL = 'azure://tradelifecycledata.blob.core.windows.net/trade-lifecycle-landing/landing/client_reference/'
    STORAGE_INTEGRATION = AZURE_TRADE_INTEGRATION;

CREATE OR REPLACE STAGE PRODUCT_STAGE
    URL = 'azure://tradelifecycledata.blob.core.windows.net/trade-lifecycle-landing/landing/product_master/'
    STORAGE_INTEGRATION = AZURE_TRADE_INTEGRATION;

CREATE OR REPLACE STAGE COUNTERPARTY_STAGE
    URL = 'azure://tradelifecycledata.blob.core.windows.net/trade-lifecycle-landing/landing/counterparty_reference/'
    STORAGE_INTEGRATION = AZURE_TRADE_INTEGRATION;

CREATE OR REPLACE STAGE FX_STAGE
    URL = 'azure://tradelifecycledata.blob.core.windows.net/trade-lifecycle-landing/landing/fx_rates/'
    STORAGE_INTEGRATION = AZURE_TRADE_INTEGRATION;


Check the stages:
SHOW STAGES;


List the files:
LIST @TRADE_EVENTS_STAGE;
LIST @CLIENT_STAGE;
LIST @PRODUCT_STAGE;
LIST @COUNTERPARTY_STAGE;
LIST @FX_STAGE;




