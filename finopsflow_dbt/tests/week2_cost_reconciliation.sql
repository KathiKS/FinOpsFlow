with baseline as (
    select currency, count(*) as n, sum(billed_cost) as billed,
           sum(effective_cost) as effective, sum(list_cost) as listed
    from {{ ref('stg_focus_costs') }}
    group by currency
), model_totals as (
    {% for model in ['daily_cost', 'account_cost', 'service_category_cost'] %}
    select '{{ model }}' as model_name, currency, sum(record_count) as n,
           sum(billed_cost) as billed, sum(effective_cost) as effective,
           sum(list_cost) as listed
    from {{ ref(model) }}
    group by currency
    {% if not loop.last %} union all {% endif %}
    {% endfor %}
), expected as (
    select names.model_name, baseline.*
    from baseline
    cross join (values ('daily_cost'), ('account_cost'), ('service_category_cost')) names(model_name)
)
select coalesce(e.model_name, m.model_name) as model_name,
       coalesce(e.currency, m.currency) as currency
from expected e
full outer join model_totals m using (model_name, currency)
where e.n is null or m.n is null
   or e.n <> m.n
   or e.billed is distinct from m.billed
   or e.effective is distinct from m.effective
   or e.listed is distinct from m.listed
