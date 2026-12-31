{{ config(materialized='table') }}

select service_category, provider_name, currency,
       count(*) as record_count,
       sum(billed_cost) as billed_cost,
       sum(effective_cost) as effective_cost,
       sum(list_cost) as list_cost
from {{ ref('stg_focus_costs') }}
group by service_category, provider_name, currency
