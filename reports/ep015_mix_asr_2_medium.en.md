# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | OK 1.00 |  | It didn't start with a broken lock. It started with a job offer. |
| a1b | OK 1.00 |  | Actually, the first warning came months earlier. In June, another Binance engineer, looking for an AI coding tool, downloaded a poisoned installer. |
| a1c | OK 1.00 |  | Security caught it, they replaced his laptop and changed his passwords, but his team was still in the sights of the same people. |
| a2 | OK 1.00 |  | In September, a Binance engineer was approached on a job platform by someone calling himself a project director. |
| a3 | OK 1.00 |  | There was a video interview with a friendly recruiter, then a second one with the CEO of a company that didn't exist. |
| a4 | OK 1.00 |  | At the end he was given a test. Download this project and run it. He did. On his work computer. |
| a5 | OK 1.00 |  | The setup script quietly swapped one of his tools for a copy. The copy called home to the attackers. |
| a5b | OK 1.00 |  | That tool is one developers use every day. Nobody looks at it twice. |
| a6 | OK 1.00 |  | Binance says its security software never saw it. |
| a7 | CHECK 0.92 | fifty seven → 57 | That year, Binance says it had stopped 57 attacks it linked to North Korea. This one got through. |
| a8 | CHECK 0.95 | twentieth → 20th | On the 20th of October, from that one laptop, the attackers used an internal AI tool to take over two more engineers. |
| a9 | OK 1.00 |  | One of them held a token that could launch new software inside the wallet system. |
| a10 | OK 1.00 |  | 9 days later they used it. |
| b1 | CHECK 0.95 | twenty ninth → 29th | On the evening of the 29th, the attackers logged into an engineer's computer, launched their own program, and pointed it at the service that signs Binance's transactions. |
| b1b | OK 1.00 |  | They had been inside that machine for almost three hours before the first coin moved. |
| b2 | BAD 0.73 | eighteen thousand two hundred and seventy → 18 270 | Then the transfers began. XRP first, then Solana, Optimism, and 18,270 Bitcoin. |
| b3 | OK 1.00 |  | Binance's alarms went off, withdrawals were stopped, and the money kept leaving. |
| b4 | OK 1.00 |  | because the attackers had done something cleverer than stealing a key. |
| b5 | OK 1.00 |  | Using a recent Ethereum feature, they had quietly given their own program the right to act for one of Binance's wallets. |
| b6 | OK 1.00 |  | Think of it as a spare key, cut and hidden on the blockchain itself, shutting the front door, didn't remove it. |
| b6b | CHECK 0.94 | fifty → 50 | To set it up, they had signed 50 transactions in a row. Each one looked like routine work. |
| b7 | OK 1.00 |  | and no single person at Binance could cancel it. The wallet needed several parties to sign, so Binance had to build a way out, on the spot. |
| b8 | BAD 0.77 | thousand nine hundred and sixty two → 962 | The last stolen transfer cleared at four minutes to midnight. 2,962 ether. |
| b9 | OK 1.00 |  | At ten past midnight, the spare key was finally destroyed, four hours after it began. |
| d1 | OK 1.00 |  | Six hours after the theft, a single wallet on the Tron network began paying out tiny amounts to hundreds of brand new addresses. |
| d2 | BAD 0.78 | thousand seven hundred → 700 | Then thousands. About 7,700 in the end. |
| d3 | OK 1.00 |  | At its peak, it sent a transaction every three seconds, for two days. |
| d4 | OK 1.00 |  | From there, the money crossed into other blockchains through bridges, six of them in two and a half hours. |
| d4b | OK 1.00 |  | A bridge locks coins on one blockchain and hands out matching coins on another. For anyone following the trail, the money suddenly changes language. |
| d5 | BAD 0.87 | thorchain → torchain; thorchain → torchain | The XRP went out through a swap service called Torchain until Torchain kept halting it. |
| d6 | OK 1.00 |  | The Solana was sold, bridged, and turned into Bitcoin. Some Ether went into tornado cash. |
| d6b | CHECK 0.97 | dollars → ∅ | A privacy service called Privacy Cash took in nearly $7 million and then shut its doors to new deposits. |
| d7 | OK 1.00 |  | Then, for a while, it went quiet. |
| d8 | BAD 0.71 | the seventeenth of → 17; ether → efa; eight hundred and sixty → 860; dollars → ∅ | On 17 November it woke up, in four mornings almost half a million EFA moved, about $860 million. |
| d9 | CHECK 0.92 | thousand → 000 | Always in batches of 12,000. Always in the same early window. |
| d10 | BAD 0.88 | coinjoins → coin joins | The ether was swapped into bitcoin, and the bitcoin went into coin joins. |
| d10b | OK 1.00 |  | Why Bitcoin? Because unlike a digital dollar, there is no company that can freeze it. |
| d11 | CHECK 0.94 | coinjoin → coin join | A coin join is a big shared transaction. Hundreds of people put coins in and take coins out. Afterwards, nobody can say whose coin is whose. |
| d12 | BAD 0.71 | fourteen thousand three hundred → 14 300; eight hundred and thirty → 830; dollars → ∅ | By mid-December, at least 14,300 Bitcoin from this theft had gone through them, about $830 million. |
| d13 | BAD 0.72 | twenty seven thousand → 27 000; sixteen → 16; ninety thousand → 90 000 | The blockchain analysts at Elliptic counted more than 27,000 wallets on 16 blockchains and about 90,000 transactions. |
| d14 | OK 1.00 |  | On Tron, every dollar was moved about nine times. |
| d15 | CHECK 0.93 | sixteen → 16; dollars → ∅ | And about $16 million landed in wallets that also held money from another exchange theft this year, the BitGet hack. |
| e1 | BAD 0.86 | ∅ → the shawbring | In December, the selling sped up. The Shawbring |
| e2 | BAD 0.59 | seventeen thousand → 17 000; thousand → 000; twenty six thousand thirty eight → 26 000 38; dollars → ∅; twenty four → 24 | One wallet sold 17,000 Ether in a day, then 12,000, then 26,000, $38 million in 24 hours. |
| e3 | OK 1.00 |  | Every batch took the same road. Ether into dollars. Dollars into Bitcoin. Bitcoin into a coinjoin. |
| e4 | BAD 0.62 | the fifteenth of → 15; a hundred and fifty thousand → 150 000 | On 15 December, that wallet still held more than 150,000 Ether. |
| e5 | CHECK 0.92 | ∅ → and | And then there's the strangest part, and... |
| e6 | BAD 0.73 | eighteen thousand two hundred and seventy → 18 270; and a half → five; dollars → ∅ | The 18,270 Bitcoin taken on the first night, worth around $1.5 billion that day, have not moved. Not once. |
| e7 | CHECK 0.91 | nineteen → 19 | They sit in 19 addresses that the whole world is watching. |
| e7b | OK 1.00 |  | If they move, every exchange working from the FBI's list will see it. |
| e8 | OK 1.00 |  | As far as anyone can see on the blockchain, none of the money has been confirmed as cashed out. Not yet. |
| e9 | BAD 0.90 | chainalysis → chanalysis | Chanalysis expects the cashing out to run well into 2027. |
| e9b | CHECK 0.95 | twenty nine → 29 | In 2025, stolen stablecoins sat in wallets linked to North Korea for more than a day before moving. This year Chainalysis says the average was 29 minutes. |
| e10 | CHECK 0.98 | dollars → ∅ | Their count for the whole year, more than $10 billion stolen in crypto. About two-thirds of it in this one night. |
| e11 | OK 1.00 |  | And North Korea, they say, is behind roughly 8 billion of it. |
| e12 | BAD 0.83 | the twenty sixth of → 26 | Binance's customers were made whole. By 26 November, every withdrawal was open again. |
| e13 | OK 1.00 |  | The bill was paid by Binance itself out of its own reserves. |
| f1 | CHECK 0.94 | point → ∅ | So where did the 6.3 billion go? |
| f2 | OK 1.00 |  | Almost half was frozen within hours. |
| f3 | OK 1.00 |  | A pile of Bitcoin is sitting still, waiting. |
| f4 | OK 1.00 |  | And the rest went through thousands of wallets, a few bridges, and a mixer that never asks whose money it is. |
| f4b | OK 1.00 |  | None of it needed a miracle. No blockchain was broken. What broke was one person's trust in a stranger who offered him a job. |
| f5 | OK 1.00 |  | It all began with a job interview and a test run on the wrong computer. |
| f6 | OK 1.00 |  | This is Siphon Files. Every claim in this video is sourced in the description. |
| r1 | OK 1.00 |  | Now the race began, more than half of what was taken wasn't Bitcoin or Ether, it was stablecoins, digital dollars. |
| r2 | OK 1.00 |  | And digital dollars have a weakness. The companies that issue them can freeze them. |
| r3 | BAD 0.77 | thirty seven → 37; and a half → five | Tether froze its coins 37 minutes after they landed, more than 1.5 billion. |
| r4 | BAD 0.80 | eight hundred and twenty three → 823 | Circle froze all $823 million of its USDC before a single coin moved. |
| r5 | BAD 0.87 | seven hundred and eighty six → 786 | But in those first minutes, the attackers had already swapped about 786 million dollars of stablecoins into things nobody can freeze. |
| r6 | BAD 0.78 | point eight five → 85; dollars → ∅ | Altogether, $2.85 billion was frozen or caught. Almost half. |
| r6b | OK 1.00 |  | Binance's co-founder, Yi He, posted the line the market needed. User funds are safe. Binance will cover all hacking losses. |
| r6c | BAD 0.88 | ninety eight per cent → 98 | Within two days, Binance said it had put back 98% of the missing coins out of its own pocket. |
| r7 | CHECK 0.91 | tradertraitor → trader trader | Two days later, the FBI named the thieves, North Korea, it said, a unit it calls Trader-Trader. |
| r8 | CHECK 0.92 | six hundred → 600 | It published more than 600 wallet addresses and asked every crypto company in the world to block them. |
| r9 | OK 1.00 |  | The other half was already on the run. |
| t1 | CHECK 0.94 | twenty ninth → 29th | At five past eight in the evening, on the 29th of October, 2026, five wallets inside the world's biggest crypto exchange started sending money out. |
| t2 | BAD 0.70 | two hundred and thirty three → 233 | In 4 minutes, 233 million XRP were gone. |
| t3 | CHECK 0.96 | point → ∅; dollars → ∅ | By midnight, the total was about $6.3 billion, the largest crypto theft ever recorded, more than four times the record before it. |
| t4 | OK 1.00 |  | Binance told its customers they would not lose a cent, and it paid the bill itself. |
| t5 | CHECK 0.96 | dollars → ∅ | But $6 billion doesn't just vanish. It has to go somewhere. |
| t6 | OK 1.00 |  | Two months later, part of it is still moving. So where did the money go? |
| t6b | OK 1.00 |  | This is the story of that money hop by hop, from a fake job interview, to a frozen fortune, to a pile of Bitcoin nobody has touched. |

38 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a4 | Download@2.1s p0.50 |
| a5 | home@4.1s p0.46 |
| a7 | it@1.4s p0.48 |
| a8 | the@0.3s p0.41 |
| b7 | and@0.0s p0.39 |
| b8 | ether.@5.3s p0.54 |
| b9 | ten@0.3s p0.42 |
| d2 | Then@0.0s p0.59 |
| d5 | Torchain@2.4s p0.54 |
| d6b | Cash@1.9s p0.53 |
| d8 | EFA@4.4s p0.31 |
| d9 | Always@0.0s p0.55 |
| d10 | ether@0.3s p0.38, joins.@3.5s p0.50 |
| d10b | Bitcoin?@0.4s p0.56 |
| d14 | nine@2.6s p0.54 |
| e3 | coinjoin.@5.7s p0.58 |
| e4 | Ether.@4.4s p0.44 |
| e10 | Their@0.0s p0.48 |
| e13 | out@2.1s p0.53 |
| f3 | Bitcoin@0.7s p0.59 |
| f4 | And@0.0s p0.34 |
| r1 | Bitcoin@3.2s p0.53 |
| r3 | 1@3.9s p0.37 |
| r6b | Yi@1.7s p0.56, He,@1.7s p0.39 |
| r7 | Trader@5.1s p0.34 |
| t1 | five@0.3s p0.44 |
| t2 | 4@0.3s p0.59 |
| t6b | hop@1.4s p0.33 |
