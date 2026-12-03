# Changelog

All notable changes to the FundsXML schema are documented in this file.
New schema nodes are also marked in the XSD with `<xs:appinfo source="@since X.Y.Z"/>`.

## [4.2.12] - Unreleased

### Added

Initial and maintenance margin for futures. All new elements are optional, so existing documents remain valid.

Position level (`FundsXML4_PortfolioData.xsd`), type `FundAmountType`:

- `Position/Future/InitialMargin` – initial margin deposited for the futures position as of the valuation date
- `Position/Future/MaintenanceMargin` – minimum margin level for the position; falling below it triggers a margin call

Asset master data (`FundsXML4_AssetMasterData.xsd`), type `AmountType`:

- `Asset/AssetDetails/Future/InitialMarginPerContract` – initial margin requirement per contract as set by the exchange or clearing house
- `Asset/AssetDetails/Future/MaintenanceMarginPerContract` – maintenance margin requirement per contract as set by the exchange or clearing house

In `Position/Future` the new elements are placed between `BookRate` and `VariationMarginDaily`; in the asset master data they follow `InitialMarginMethod`.

Additional predefined classification systems for companies (`FundsXML4_Core.xsd`). New values of `CompanyListedClassificationType`, usable in `CompanyType/OtherClassification/@ListedType` (issuer, counterparty, management company, custodian, ...):

- `ÖNACE 2025` – Austrian version of NACE Rev. 2.1
- `ISIC Rev 4`, `ISIC Rev 5` – UN International Standard Industrial Classification
- `NAICS` – North American Industry Classification System
- `GICS`, `ICB`, `BICS`, `TRBC` – commercial industry classifications (MSCI / S&P, FTSE Russell, Bloomberg, LSEG)
- `ESA 2010` – institutional sector code according to ESA 2010, e.g. `S.11`, `S.122`
- `ISO 20275 ELF` – Entity Legal Form code as maintained by GLEIF

Nominal value per piece for bonds and commercial papers listed in pieces (`FundsXML4_AssetMasterData.xsd`), type `AmountType`, optional:

- `Asset/AssetDetails/Bond/NominalValuePerPiece` – nominal (face) value of one piece of the bond
- `Asset/AssetDetails/CommercialPaper/NominalValuePerPiece` – nominal (face) value of one piece of the CP/CD

To be delivered if `ListingUnit` is `P` (pieces). `Position/Bond/Nominal` resp. `Position/CommercialPaper/Nominal` then holds the number of pieces, and the total nominal of the position is the number of pieces multiplied by the nominal value per piece. In both types the new element follows `ListingUnit`.

Machine-readable kind of share class fee (`FundsXML4_ShareClassData.xsd`), optional:

- `ShareClass/Fees/Fee/ListedType` – kind of fee from a code list, placed after `Type`: `MANAGEMENT`, `PERFORMANCE`, `ALL_IN`, `ADMINISTRATION`, `CUSTODY`, `DISTRIBUTION`, `SUBSCRIPTION`, `REDEMPTION`, `CONVERSION`, `OTHER`

`Type` stays mandatory free text and keeps the wording of the prospectus. Before, fees could only be compared between suppliers by interpreting that text.

Credit, securitisation and convertible bond characteristics in the asset master and portfolio data. They are regular core elements without TPT codes. Their values are at least as granular as the Solvency II Tripartite Template, so TPT V7 and V8 can be generated from them; the mapping is documented in `docs/REGULATORY_REPORTING.md`. All new elements are optional.

Asset master data (`FundsXML4_AssetMasterData.xsd`):

- `Asset/AssetDetails/Bond/SecuritisationCategory` and `Asset/AssetDetails/CommercialPaper/SecuritisationCategory` – securitisation category under Delegated Regulation (EU) 2015/35 (element and type deliberately carry no Solvency II prefix, as the core schema is regulation-neutral), new type `SecuritisationCategoryType` with the values `NotAssessed`, `STSSenior`, `STSNonSenior`, `Resecuritisation`, `NonSTSSenior`, `NonSTSNonSenior`, `NonSTSOther`, `TransitionalArt178a1`, `TransitionalArt178a3`, `TransitionalArt178a4`, `GuaranteedEIBEIF`, `NotASecuritisation`
- `Asset/AssetDetails/Bond/ExpectedMaturityDate` – expected maturity taking prepayments and option exercise into account; follows `MaturityDate`
- `Asset/AssetDetails/Bond/Seniority` – ranking in insolvency or resolution: `SeniorSecured`, `SeniorUnsecured`, `SeniorNonPreferred`, `Subordinated`, `Tier2`, `AdditionalTier1`
- `Asset/AssetDetails/Bond/BailIn` – treatment under a resolution regime: `NotAssessed`, `Statutory`, `Contractual`, `Excluded`, `NotApplicable`
- `Asset/AssetDetails/Bond/PaymentInKind` – payment-in-kind feature with `Type` (`None`, `Full`, `Partial`, `Toggle`), `Settlement` (`Capitalised`, `AdditionalSecurities`) and `Rate`

In `BondType` the category, `Seniority`, `BailIn` and `PaymentInKind` follow `Tranche`; in `CommercialPaperType` the category follows `IsAssetBacked`.

Company type (`FundsXML4_Core.xsd`), new value of `CompanyType/Type`:

- `Financial vehicle corporations engaged in securitisation transactions` – ESA 2010 sector S.125

Risk codes (`FundsXML4_PortfolioData.xsd`), new values of `RiskCode/ListedCode`:

- `CONVEXITY`, `CREDIT SENSITIVITY`, `CREDIT SENSITIVITY TO EXPECTED MATURITY`, `MODIFIED DURATION TO EXPECTED MATURITY`, `Z-SPREAD`

Convertible bonds:

- `Asset/AssetDetails/Bond/ConvertibleBond/UnderlyingUniqueID` (`FundsXML4_AssetMasterData.xsd`, `xs:IDREF`) – reference to the asset into which the bond can be converted, giving access to the master data of the underlying (name, currency, issuer). Follows `Underlying`, which keeps holding the identifiers only
- `Position/Bond/BondFloor` and `Position/Bond/OptionPremium` (`FundsXML4_PortfolioData.xsd`, `FundAmountType`) – bond floor and premium of the embedded conversion option. Both follow `CollateralValue`

Solvency II TPT V8 (`FundsXML4_RegulatoryReporting_SolvencyII.xsd`):

- `RegulatoryReportings/IndirectReporting/TripartiteTemplateSolvencyII_V8` (type `TripartiteTemplateSolvencyIIType_V8`) – Tripartite Template version 8.0 according to the official FinDatEx version of 2026-10-08 (post consultation; draft of 2026-07-07), published unchanged on 2026-10-28 together with the technical annex. December 2026 production uses V7, V8 is mandatory from the end-of-March 2027 production. Against V7, 20 datapoints are removed, issuer identification accepts non-LEI codes, the securitisation category `e` is split into `e1`, `e2` and `e3`, and the datapoints 150 and 151 are new
- `SIIPositionType_V8`: `DerivativeOrConvertible/OptionCharacteristics/Convertible` with `BondFloor` (TPT 127) and `OptionPremium` (TPT 128), both `xs:decimal` and optional – bond floor and option premium of convertible instruments, named as in the earlier versions (`SIIPositionType`, `_V6`, `_V7`) and in the FundsXML XPath column of the FinDatEx template. Follows `ExerciseType`

Machine-readable PRIIPs key information document (KID) with ESAP metadata (`FundsXML4_RegulatoryReporting_PRIIPsKID.xsd`, new module). One `PRIIPsKID` per fund or group of share classes with the content sections of Delegated Regulation (EU) 2017/653 (general information, product description, risks and return with summary risk indicator and performance scenarios, costs over time and composition of costs, holding period, complaints, other relevant information) and the metadata for the submission to the European single access point (ESAP) according to Implementing Regulation (EU) 2025/1338. All new nodes are optional, so existing documents remain valid.

- `RegulatoryReportings/DirectReporting/PRIIPsKIDs/PRIIPsKID` – container in the direct (B2B) reporting block, placed after `KIIDs`; `DocumentID` is unique within `PRIIPsKIDs` (`xs:unique`)
- `ControlData/ModuleUsage/Module/Name` – new value `RegulatoryReporting_PRIIPsKID`
- `FundsXML4_RegulatoryReporting_PRIIPsKID_No.xsd` – stub to exclude the module

New core types (`FundsXML4_Core.xsd`) introduced for reuse by the KID module. The existing anonymous definitions now reference them; the allowed values are unchanged:

- `EarningUseType` (`D`, `P`, `R`) – used by `ShareClassTypeType/EarningUse` and `PRIIPsKID/GeneralInformation/ShareClasses/ShareClass/EarningUse`
- `SFDRProductTypeType` (`0`, `6`, `8`, `9`) – used by `FundStaticData/SFDRProductType` and `PRIIPsKID/ProductDescription/Objectives/SFDRProductType`
- `Text140Type`, `Text5000Type` – additional lengths of the text type family

Value constraints in the KID module: holding periods (`PRIIPsKID_PeriodType`) are positive with exactly one unit (`P[1-9][0-9]*[YMD]`, e.g. `P5Y`, `P18M`), returns (`PRIIPsKID_ReturnPercentageType`) cannot be below `-100`, cost rates and cost impacts (`PRIIPsKID_CostPercentageType`) cannot be negative, and a share class must carry at least one identifier (`xs:assert` on `PRIIPsKID_ShareClassType`).

Further source elements for datapoints of the Solvency II Tripartite Template (TPT V8), named without reference to the template; the TPT mapping is documented in `docs/REGULATORY_REPORTING.md`. All new elements are optional.

Core types (`FundsXML4_Core.xsd`):

- `CreditQualityStepType` – credit quality step `0` to `6`, `9` = no rating available
- `EligibilityAssessmentType` – `NotAssessed`, `Eligible`, `NotEligible`

Asset master data (`FundsXML4_AssetMasterData.xsd`):

- `Asset/AssetDetails/Bond/Coupon/Type` – new value `inflation` for inflation-linked bonds (TPT 32)
- `Asset/AssetDetails/Bond/Coupon/CapRate` and `FloorRate` – cap and floor of a variable coupon in percent per annum; follow `OffsetBPS` (TPT 42)
- `Asset/AssetDetails/Bond/CoveredBondFlag` – covered bond (Pfandbrief, Directive (EU) 2019/2162); follows `GuaranteeType` (TPT 55)
- `Asset/InfrastructureInvestmentKind` (`Project`, `Corporate`), `Asset/Type1EquityEligibility`, `Asset/LongTermEquityEligibility`, `Asset/LegislativeProgrammeEligibility` – assessments under Art. 1 (55a/55b), 168a, 171a/171d and 173 of Delegated Regulation (EU) 2015/35; follow `InfrastructureInvestmentType` (TPT 132, 134, 150, 151)
- `Asset/CreditQualityStep` (`CreditQualityStepType`) – follows `Ratings` (TPT 59, 89)

Share class (`FundsXML4_ShareClassData.xsd`):

- `ShareClass/LongTermEquityEligibility` – self-assessment of the fund for the long-term equity investment treatment; follows `PEA_EligibleFlag` (TPT 150 for holders of the fund)

Portfolio data (`FundsXML4_PortfolioData.xsd`), `Position` before `CustomAttributes`:

- `DerivativePurpose` (`Hedging`, `EfficientPortfolioManagement`, `Investment`) and `SystematicRollFlag` (TPT 65)
- `PlaceOfDeposit` – country of the place of deposit (TPT 107)
- `ValuationMethod` (`QuotedPriceSameAsset`, `QuotedPriceSimilarAsset`, `AlternativeValuation`, `AdjustedEquityMethod`, `IFRSEquityMethod`, `Other`) (TPT 110)

TPT 95 (original portfolio of look-through positions) needs no element: FundsXML keeps the fund hierarchy (investee fund as position of type `ShareClass` with its own `Funds/Fund` block, or `Portfolio/PositionsDecomposed`).

Liquidity management tools (`FundsXML4_FundStaticData.xsd`), optional:

- `FundStaticData/LiquidityManagement` and `SubfundStaticData/LiquidityManagement` – liquidity management tools selected for the fund or subfund, one `Tool` per selected tool (`SUSPENSION`, `REDEMPTION_GATE`, `NOTICE_PERIOD_EXTENSION`, `REDEMPTION_FEE`, `SWING_PRICING`, `DUAL_PRICING`, `ANTI_DILUTION_LEVY`, `REDEMPTION_IN_KIND`, `SIDE_POCKETS`); at least two tools other than suspension and side pockets have to be selected

Redemption restrictions of the share class (`FundsXML4_ShareClassData.xsd`), `ShareClass/RedemptionRestrictions`, optional:

- `NoticePeriodMonths` – number of months by which a redemption has to be announced, as a standing feature of the share class (not a notice period extended as a liquidity management tool)
- `RedemptionAllowance` – amount an investor may redeem per period (`CALENDAR_MONTH`, `CALENDAR_HALF_YEAR`, `CALENDAR_YEAR`) without observing the minimum holding period and the notice period; repeatable, optionally limited to units acquired in a date range (`AppliesToUnitsAcquiredFrom` / `To`) and to a validity period (`ValidFrom` / `ValidTo`)

EMT V4.2 and V4.3 (`FundsXML4_RegulatoryReporting_EMT.xsd`):

- `TargetMarket/ClientObjectives/OtherSpecificInvestmentNeed` (05115) – `N` (no), `I` (Islamic banking) or `O` (other)
- `AdditionalInformationUK2/ProducesClientFacingDisclosuresUK` (10060) – see Changed

### Fixed

- `AssetDetails/Repo/Legs/Leg/ReferenceRateIndexUniqueID`: type changed from `xs:ID` to `xs:IDREF`. The element links to the index asset in `AssetMasterData`, so a correct reference repeated that asset's `UniqueID` and made the document invalid as a duplicate ID, while a reference to a missing asset went unnoticed. Documents with a correct reference now validate; a reference to a non-existent asset is reported
- TPT V7 and V8, `Redemption/PIK` (TPT 146): contradicting facets `minInclusive=1` / `maxInclusive=2` removed. The values `0` (no PIK), `3` and `4` of the enumeration were rejected before
- TPT V6, V7 `LookThroughIdentifier` and V8 `OriginalPortfolioIdentification` (TPT 95): type changed from `ISINType` to `xs:string`, as the datapoint allows "ISIN or CUSIP or any other identification"
- `TripartiteTemplateSolvencyII_V8`: `@since` corrected to 4.2.12, and the non-English documentation named version 7.0 and its date
- TPT `DerivativeOrConvertible/OptionCharacteristics/ConversionRatio` (V4, V6, V7) and `ConversionFactor` (V8), TPT 62: now optional. The datapoint applies to convertible bonds (CIC 22) only, but the element was mandatory, so an option with `CallPutType`, `StrikePrice` or `ExerciseType` could not be delivered without a dummy value
- TPT V8 aligned with the published FinDatEx template (2026-10-28): `QRTPortfolioInformation/FundIssuer/FundIssuerCode` (115) and `FundIssuerGroup/FundIssuerGroupCode` (119) are `LEICodeType`, as the technical annex requires LEIs for 115, 119 and 140; `PortfolioName` (3), `IssuerName` (46), `NameOfTheGroupOfTheIssuer` (49), `NameOfTheUnderlyingAsset` (70), `IssuerNameOfTheUnderlyingAsset` (80) and `NameOfTheGroupOfTheIssuerOfTheUnderlyingAsset` (83) are limited to 255 characters; `QRTPositionInformation/PlaceOfDeposit` (107) is an `ISOCountryCodeType`
- `ControlData/Version`: enumeration value `4.2.12` added, so that documents using the elements introduced in this version can declare it
- `FundsXML4.xsd` (flattened production schema) regenerated from `include_files/`. It was last built on 27 October 2026 and lacked the changes made in the modules since: the PRIIPs KID module, the TPT V8 source elements of the core (`Asset/CreditQualityStep`, `Bond/CoveredBondFlag`, `Coupon/CapRate` …), the alignment with the published TPT V8 template, `SecuritisationCategory` and others, so documents using them were rejected by the flattened schema only. It is now generated by `scripts/flatten_schema.py`: imports, the root element, complex types, then simple types, each sorted by name, every component copied from its module

### Changed

- EMT V4.2 and V4.3, `AdditionalInformationUK2/OtherSpecificInvestmentNeed` renamed to `ProducesClientFacingDisclosuresUK`: the element carries datapoint 10060 (client-facing disclosures produced: `Y`, `I`, `N`), not the specific investment need, which is now `TargetMarket/ClientObjectives/OtherSpecificInvestmentNeed` (05115). The old name remains valid as a deprecated alternative in an `xs:choice`, so existing documents stay valid; one of the two names may be used, not both. It will be removed in a future version

- `AssetTypeType` (`FundsXML4_AssetMasterData.xsd`): each of the 23 codes of `Asset/AssetType` (`EQ`, `BO`, … `AC`, … `CR`) now has its own documentation in all eleven languages, naming the `AssetDetails` child that carries its details (e.g. `AC` = account of the fund, `AssetDetails/Account`). The codes themselves are unchanged; tools that read the schema (code lists, editors, AI tools) now show the meaning of each code instead of the bare code.

- Exchange fields use `MICCodeType` (ISO 10383), which now also checks the form of the code: four upper-case letters or digits (`[A-Z0-9]{4}`, e.g. `XETR`, `XNYS`). Valid MICs stay valid; values that are not MICs are now reported:
  - `MICCodeType` (`FundsXML4_Core.xsd`): pattern added to the length restriction. This affects all elements of the type: `AssetDetails/*/StockMarket`, `Transaction/Exchange` and the EMIR `ExecutionVenue`
  - `AssetDetails/Commodity/StockMarket` (`FundsXML4_AssetMasterData.xsd`): type changed from `xs:string` to `MICCodeType`, like `StockMarket` of the other asset types
  - `StockExchanges/Exchange` of fund and subfund (`FundsXML4_FundStaticData.xsd`) and `ShareClass/MarketPlaces/MarketPlace/MarketIdentifierCode` (`FundsXML4_ShareClassData.xsd`): the anonymous four-character string type is replaced by `MICCodeType`

- Duplicated anonymous types replaced by named types in `FundsXML4_Core.xsd` (`@since 4.2.12`), so that a new value is added in one place. The allowed values and the structure are unchanged; length facets that every value already met were dropped:
  - `FundsXML4_FundStaticData.xsd`, fund and subfund: `OpenClosedEnded` → `OpenClosedEndedType`, `ClosedType` → `FundClosedType`, `ManagementType` → `FundManagementType`, `SalesCategory` → `SalesCategoryType`
  - `FundsXML4_ShareClassData.xsd`: `ActionCode` of `Price`, `Distribution`, `Flow` and `PerformanceFigures` → `ActionCodeType`
  - `FundsXML4_AssetMasterData.xsd`: `Listing` → `ListingCodeType` (bond, commercial paper, equity, REIT, share class, warrant) and `ListingCodeWithOTCType` (option, future, commodity: additionally `O`); in option, future, warrant and convertible bond `CallPutIndicator` → `CallPutIndicatorType`, `ExecutionStyle` → `ExecutionStyleType`, `ExecutionType` → `ExecutionPartyType`, `FixingType` → `FixingMethodType`, `QuoteType` → `QuoteUnitType`, `MarginMethod` → `MarginMethodType`, `InitialMarginMethod` → `InitialMarginMethodType`, `Quotation` → `DerivativeQuotationType`
  - Not merged: `ListedRole` of fund and subfund companies, whose value lists differ, and `Tick`, whose `TickSize` and `TickValue` are optional in one asset type and mandatory in the others
  - Code generated from the schema (e.g. JAXB) gets named classes for these types instead of nested ones

- Documentation only, no structural change:
  - EET fields 80020 to 80050 (four template versions) and 20170: the English documentation contained Spanish text; English wording restored, and the Spanish text of 20170 moved to its own slot
  - `AssetMasterData`: the French, Dutch, Czech, Hungarian, Danish, Polish and Swedish documentation of `AssetDetails/Loan`, `AssetDetails/Right`, `Ratings/Rating`, `RealEstateCompany`, `Yields`, `Coupon/Type`, `Coupon/PaymentFrequency`, `Coupon/BaseIndex`, `Redemption/Frequency`, `ConvertibleBond/ConversionRatio` and `ConvertibleBond/ContractSize` repeated the Spanish or a placeholder text and is now translated; a few Spanish and Italian texts of these elements were corrected as well
  - Missing documentation languages completed: every annotation with an English text now carries all eleven languages (1,973 texts added in `RegulatoryReporting_SolvencyII`, `PortfolioData`, `FundStaticData`, `RegulatoryReporting_EET`, `ShareClassData`, `AssetMasterData`, `RegulatoryReporting_EMT`, `AssetMgmtCompDynData` and `CountrySpecificData_DE`). 164 of them were taken over from identical English texts elsewhere in the schema, the others are new machine translations that have not been reviewed by native speakers
  - Mixed-language documentation corrected: 1,425 texts that contained English, Spanish, Dutch or German fragments in another language slot, or the untranslated English text, were rewritten in the slot's language (all modules, mainly `RegulatoryReporting_EET`, `_EMT`, `_SolvencyII`, `_PRIIPS`, `AssetMasterData` and `TransactionData`); 18 of them are English slots that contained German, French or Spanish text. Machine-corrected, not reviewed by native speakers
  - Datapoint identifiers restored in 547 translated texts of EET, EFT and PRIIPS (e.g. `10000_Hersteller_Name` back to `10000_Manufacturer_Name`); the identifier had been translated along with the description
  - TPT V7 `Securitisation/Securitised` (TPT 56): range corrected to a–j and the meaning of the codes added (English and German)
  - TPT V8, wording of the post-consultation template: `IssuerIdentificationCode` (47), `IdentificationOfTheGroup` (50), `IssuerIdentificationCodeOfTheUnderlyingAsset` (81) and `IdentificationOfTheGroupOfTheUnderlyingAsset` (84) are alphanumeric with up to 20 characters; `GroupingCodeForMultipleLegInstruments` (16) is alphanumeric with up to 255 characters, its text had been copied from the contract size datapoint
  - TPT V8 `Securitisation`: codification is up to two characters (`e1`, `e2`, `e3`); `TPTVersion` names V8.0 as consultation draft instead of a date placeholder
  - `AssetTypeType`: `SC` is the share class (formerly fund), not "Structured Credit"
  - Spanish text in the English and German documentation replaced for `AssetDetails/Loan`, `AssetDetails/Right`, `Ratings/Rating`, `RealEstateCompany`, `Yields`, and in `Bond` and `CommercialPaper` for `Coupon/Type`, `Coupon/PaymentFrequency`, `Coupon/BaseIndex` and (Bond) `Redemption/Frequency`
  - `Bond/Tranche` described as the number of the issue tranche; Dutch text of `Tranche` and `Securitized` was Spanish
  - Core elements without language-tagged documentation now carry all eleven languages: 63 texts in `PortfolioData` (position details such as `Position/Account`, `Position/Swap`, `PositionsDecomposed/LookThroughLevels`, `RiskCode/ListedCode`, `BreakDowns`) and `AssetMasterData` (`Repo`), which had an English text without `xml:lang` only. `Account/AccountType`, `ControlData/RelatedDocumentIDs/RelatedDocumentID` and the root `ds:Signature` had no documentation and are now documented. German texts written by hand, the other languages are machine translations that have not been reviewed by native speakers
  - Core documentation made more precise for 71 elements in `AssetMasterData`, `PortfolioData`, `ShareClassData` and `TransactionData` whose texts only repeated the element name: units and conventions (interest, credit, debit and repo rates in percent per year; durations in years; index and pool factors with their meaning), the codes of enumerations (`OptionDirection`, `Redemption/Type`, `ResetType`, `DividendStatus`, `Expense/Type`), the currency an amount is in (`FXForward/AmountBuy`, `AmountSell`, `Swap/Legs/Leg/Notional`), distribution dates (ex, record) and identifiers (`TransactionID`, `EarningID`, `AssetUniqueID`). `RealEstate/InvestmentCosts` had German texts in the English slot. `Fee/Type` now states that it is free text without a code list. German texts written by hand, the other languages are machine translations that have not been reviewed by native speakers

- Documentation of `ConvertibleBond/ConversionPrice` and `ConversionRatio` made precise in English and German (price per share resp. number of shares per bond); the English text of `ConvertibleBond/ContractSize` was German. No structural change

- German documentation of `ListingUnit` in `BondType` and `CommercialPaperType` corrected: the value for pieces is `P` (text said `S`). No structural change

- German documentation of `Commodity/ListingUnit` corrected: the values are `P` (pieces) and `U` (units); the text described `S` and `N`. No structural change

- `CompanyType/OtherClassification`:
  - Documentation corrected: the element holds classifications, not identifiers (text had been copied from `OtherID`)
  - `ListedType="SIC"` is now documented as the US Standard Industrial Classification 1987; UK SIC 2007 is to be delivered via `FreeType`
  - Attribute `FreeType` is now of type `Text64Type` (was untyped). **Potentially restricting:** free type names longer than 64 characters are no longer valid

- Documentation of `Position/Future/VariationMarginDaily` and `Position/Future/VariationMarginOverall` made precise (no structural change):
  - `VariationMarginDaily` – variation margin of the valuation date, i.e. the daily mark-to-market settlement since the previous valuation date
  - `VariationMarginOverall` – cumulative variation margin since the position was opened
  - Sign convention for both: positive = received by the fund, negative = paid
  - Missing French and Dutch documentation added

### Example

```xml
<Position>
  <UniqueID>ID_FUT_1</UniqueID>
  ...
  <Future>
    <Contracts>10</Contracts>
    <InitialMargin>
      <Amount ccy="EUR" isFundCcy="true">32000.00</Amount>
    </InitialMargin>
    <MaintenanceMargin>
      <Amount ccy="EUR" isFundCcy="true">29000.00</Amount>
    </MaintenanceMargin>
    <VariationMarginDaily>
      <Amount ccy="EUR" isFundCcy="true">-1250.00</Amount>
    </VariationMarginDaily>
    <VariationMarginOverall>
      <Amount ccy="EUR" isFundCcy="true">4800.00</Amount>
    </VariationMarginOverall>
  </Future>
</Position>
```

```xml
<Issuer>
  <Identifiers>
    <LEI>529900T8BM49AURSDO55</LEI>
  </Identifiers>
  <Name>Test AG</Name>
  <OtherClassification ListedType="GICS">45102010</OtherClassification>
  <OtherClassification ListedType="ESA 2010">S.11</OtherClassification>
  <OtherClassification ListedType="ISO 20275 ELF">AXSB</OtherClassification>
  <OtherClassification FreeType="UK SIC 2007">62012</OtherClassification>
</Issuer>
```

```xml
<Asset>
  <UniqueID>ID_BOND_1</UniqueID>
  ...
  <AssetDetails>
    <Bond>
      <ConvertibleFlag>false</ConvertibleFlag>
      <ListingUnit>P</ListingUnit>
      <NominalValuePerPiece>
        <Amount ccy="EUR">1000.00</Amount>
      </NominalValuePerPiece>
      <MaturityDate>2031-06-30</MaturityDate>
    </Bond>
  </AssetDetails>
</Asset>
```
