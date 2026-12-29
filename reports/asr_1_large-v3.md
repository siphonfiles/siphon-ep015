# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| d5_s2 | BAD 0.81 | thor chain → thorchain; thor chain → thorchain | The XRP went out through a swap service called ThorChain, until ThorChain kept halting it. |
| d5_s3 | BAD 0.81 | thor chain → thorchain; thor chain → thorchain | The XRP went out through a swap service called ThorChain until ThorChain kept halting it. |
| d5_s4 | BAD 0.81 | thor chain → thorchain; thor chain → thorchain | The XRP went out through a swap service called ThorChain, until ThorChain kept halting it. |
| d8_s2 | BAD 0.76 | the seventeenth of → 17; eight hundred and sixty → 860; dollars → ∅ | On 17 November, it woke up. In four mornings almost half a million ether moved, about $860 million. |
| d8_s3 | BAD 0.76 | the seventeenth of → 17; eight hundred and sixty → 860; dollars → ∅ | On 17 November, it woke up. In four mornings, almost half a million ether moved. About $860 million. |
| d8_s4 | BAD 0.76 | the seventeenth of → 17; eight hundred and sixty → 860; dollars → ∅ | On 17 November it woke up, in four mornings almost half a million ether moved, about $860 million. |
| e1_s2 | OK 1.00 |  | In December, the selling sped up. |
| e1_s3 | BAD 0.86 | ∅ → and he | In December, the selling sped up, and he |
| e1_s4 | OK 1.00 |  | In December, the selling sped up. |
| e5_s2 | BAD 0.83 | strangest → strangers | And then there's the Strangers part. |
| e5_s3 | OK 1.00 |  | And then there's the strangest part. |
| e5_s4 | OK 1.00 |  | And then there's the strangest part. |
| e9_s2 | OK 1.00 |  | Chainalysis expects the cashing out to run well into 2027. |
| e9_s3 | OK 1.00 |  | Chainalysis expects the cashing out to run well into 2027. |
| e9_s4 | OK 1.00 |  | Chainalysis expects the cashing out to run well into 2027. |
| r7_s2 | CHECK 0.94 | traitor → trater | Two days later, the FBI named the thieves, North Korea it said. A unit it calls Trader Trater. |
| r7_s3 | CHECK 0.94 | traitor → trater | Two days later, the FBI named the thieves. North Korea, it said, a unit it calls Trader Trater. |
| r7_s4 | OK 1.00 |  | Two days later, the FBI named the thieves, North Korea it said, a unit it calls Trader Traitor. |

10 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|

