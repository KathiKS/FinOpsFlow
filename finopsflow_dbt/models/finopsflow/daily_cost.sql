{{ config(materialized='table') }}

select charge_date, currency,
       count(*) as record_count,
       sum(billed_cost) as billed_cost,
       sum(effective_cost) as effective_cost,
       sum(list_cost) as list_cost
from {{ ref('stg_focus_costs') }}
group by charge_date, currency
