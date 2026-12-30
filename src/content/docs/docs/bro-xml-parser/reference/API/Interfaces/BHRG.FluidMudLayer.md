---
title: FluidMudLayer
prev: false
next: false
editUrl: false
---

# Interface: FluidMudLayer

Defined in: [src/object-schema/generated/bhrg.ts:8505](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8505)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="thickness"></a> `thickness` | `number` | De dikte van de sliblaag. In m. | [src/object-schema/generated/bhrg.ts:8511](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8511) |
| <a id="colour"></a> `colour` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De kleur van de sliblaag. IMBRO/A Voor gegevens die zijn aangeleverd in het kader van archiefoverdracht kan de kleur niet bepaald zijn. | [src/object-schema/generated/bhrg.ts:8517](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8517) |
| <a id="upperboundarypositioningmethod"></a> `upperBoundaryPositioningMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De werkwijze die is gevolgd voor de bepaling van de bovenkant van de sliblaag. De dikte van de sliblaag wordt bepaald door de bovenkant en de onderkant van de laag ten opzichte van het wateroppervlak te bepalen. In veel gevallen wordt voor de positiebepaling van de bovenkant een andere methode gebruikt dan voor de positiebepaling van de onderkant. Het gegeven geeft inzicht in de nauwkeurigheid waarmee de dikte van de sliblaag is bepaald. IMBRO/A Voor gegevens die zijn aangeleverd in het kader van archiefoverdracht is zelden vastgelegd hoe de bovenkant en de onderkant van de sliblaag is bepaald. | [src/object-schema/generated/bhrg.ts:8523](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8523) |
| <a id="lowerboundarypositioningmethod"></a> `lowerBoundaryPositioningMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De werkwijze die is gevolgd voor de bepaling van de onderkant van de sliblaag. | [src/object-schema/generated/bhrg.ts:8525](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8525) |
