# FinOpsFlow Week 2 - FOCUS mapping

The existing focusdata.csv contains 44 FOCUS-style columns. Its processed Parquet is the normalization source; this is not a raw AWS CUR or Azure billing export. The custom cloud_cost_usage.csv retains its own schema and is not presented as FOCUS-compliant.

| Source fields | Standardized fields | Rule |
|---|---|---|
| Id | Id / record_id (dbt) | Unique record identifier, unchanged |
| BillingAccountId, BillingAccountName | Same | Preserve provider identifiers |
| ProviderName, PublisherName, InvoiceIssuerName | Same | Preserve source labels |
| BillingCurrency | Same / currency (dbt) | Preserve source currency; aggregate separately by currency |
| BillingPeriodStart, BillingPeriodEnd, ChargePeriodStart, ChargePeriodEnd | Same | Parse strictly to datetime64[us]; verify start <= end |
| BilledCost, EffectiveCost, ListCost | Same | Preserve source numeric values; dbt staging casts to DECIMAL(38,12) |
| ChargeCategory, ChargeClass, ChargeDescription, ChargeFrequency | Same | Preserve usage, credits, adjustments and taxes |
| ServiceCategory, ServiceName, RegionId, RegionName, AvailabilityZone | Same | Preserve source values including null optional fields |
| ResourceId, ResourceName, ResourceType, SkuId, SkuPriceId | Same | Preserve resource / SKU identity |
| CommitmentDiscountCategory, CommitmentDiscountId, CommitmentDiscountName, CommitmentDiscountStatus, CommitmentDiscountType | Same | Preserve source values, including missing fields |
| ConsumedQuantity, ConsumedUnit, ContractedCost, ContractedUnitPrice, ListUnitPrice, PricingCategory, PricingQuantity, PricingUnit | Same | Preserve pricing and usage attributes without imputation |
| SubAccountId, SubAccountName, Tags | Same | Preserve source dimensions |

All 44 fields are retained. No missing values are invented. Negative charges and zero effective costs are retained and documented; one source ListCost is missing. This is a FOCUS-style normalization and validation of the supplied data, not a claim of certified FOCUS 1.0 conformance or independent AWS/Azure CUR ingestion.

The three dbt aggregate models use charge date, billing account/provider, or service category/provider, respectively, and keep currencies separate. Missing source ServiceCategory is grouped under the explicit analytical label `Unclassified (source null)` in staging; the source remains unchanged. Each includes record count, BilledCost, EffectiveCost and ListCost sums. Charge date is derived from ChargePeriodStart.
