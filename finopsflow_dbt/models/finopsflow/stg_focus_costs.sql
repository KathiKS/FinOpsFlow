{{ config(materialized='view') }}

select
    Id as record_id,
    cast(ChargePeriodStart as date) as charge_date,
    BillingAccountId as billing_account_id,
    ProviderName as provider_name,
    coalesce(ServiceCategory, 'Unclassified (source null)') as service_category,
    BillingCurrency as currency,
    ChargeCategory as charge_category,
    cast(BilledCost as decimal(38,12)) as billed_cost,
    cast(EffectiveCost as decimal(38,12)) as effective_cost,
    cast(ListCost as decimal(38,12)) as list_cost
from {{ source('billing', 'focusdata_normalized') }}
