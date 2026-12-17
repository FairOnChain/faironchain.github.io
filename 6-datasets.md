---
layout: page
title: FairOnChain<br/> Datasets
description: "Open blockchain datasets for Bitcoin, Ethereum, Gnosis, Hoodi and Holesky, extracted from FairOnChain's own nodes and published under CC BY-SA 4.0."
permalink: /datasets
hero_video: "/assets/video/grid.mp4"
menu: datasets
---

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "DataCatalog",
  "name": "FairOnChain Blockchain Data Catalog",
  "description": "Catalog of open blockchain datasets following the FAIR principles: raw and unified on-chain data for Bitcoin, Ethereum, Gnosis and the Hoodi testnet, extracted from our own nodes and updated daily, an archive of the retired Holesky testnet, and the Open Prices dataset of crypto-asset prices read from Ethereum mainnet.",
  "url": "https://www.faironchain.org/datasets",
  "dateModified": "2026-12-17",
  "keywords": ["blockchain", "cryptocurrency", "open data", "FAIR data", "Bitcoin", "Ethereum", "Gnosis", "Hoodi", "Holesky", "crypto-asset prices"],
  "creator": {
    "@type": "Organization",
    "name": "FairOnChain",
    "url": "https://www.faironchain.org"
  },
  "provider": {
    "@type": "Organization",
    "name": "FairOnChain",
    "url": "https://www.faironchain.org"
  },
  "dataset": [
    {
      "@type": "Dataset",
      "name": "Bitcoin On-Chain Data",
      "description": "Complete Bitcoin blockchain data since the genesis block (3 January 2009), extracted from our own node and updated daily: raw blocks, transactions with their inputs and outputs, and witness data (JSON Lines, xz), plus unified tables following the FairOnChain unified data model.",
      "url": "https://www.faironchain.org/datasets#bitcoin",
      "dateModified": "2026-12-17",
      "keywords": ["Bitcoin", "BTC", "blockchain", "cryptocurrency"],
      "creator": {
        "@type": "Organization",
        "name": "FairOnChain",
        "url": "https://www.faironchain.org"
      },
      "distribution": [
        {
          "@type": "DataDownload",
          "name": "Raw data",
          "description": "Raw tables as extracted from the node: JSON Lines files compressed with xz, in one folder per day.",
          "contentUrl": "https://files.deepmining.ch/files/bitcoin/raw/",
          "encodingFormat": "application/x-xz",
          "contentSize": "852 GB"
        },
        {
          "@type": "DataDownload",
          "name": "Unified data",
          "description": "Tables of the FairOnChain unified data model: CSV files compressed with xz, in one folder per day, and registries of accounts and tokens.",
          "contentUrl": "https://files.deepmining.ch/files/bitcoin/unified/",
          "encodingFormat": "application/x-xz",
          "contentSize": "335 GB"
        }
      ],
      "subjectOf": {
        "@type": "CreativeWork",
        "name": "Croissant metadata of the Bitcoin dataset",
        "description": "Files, tables and column types in the MLCommons Croissant 1.1 format",
        "encodingFormat": "application/ld+json",
        "url": "https://www.faironchain.org/croissant/bitcoin.json"
      },
      "measurementTechnique": "Extraction from our own blockchain nodes through their JSON-RPC interfaces",
      "temporalCoverage": "2009-01-03/..",
      "isAccessibleForFree": true,
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "citation": "N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, SoK: Unified Blockchain Data Structure, 2025 7th International Conference on Blockchain Computing and Applications (BCCA), IEEE, 2025, pp. 310-325, https://doi.org/10.1109/BCCA66705.2025.11229695"
    },
    {
      "@type": "Dataset",
      "name": "Ethereum On-Chain Data",
      "description": "Complete Ethereum blockchain data since the first block (30 July 2015), extracted from our own nodes and updated daily: raw blocks, transactions, traces, logs, native, ERC-20 and ERC-721 transfers and contract creations (CSV, xz), plus unified tables following the FairOnChain unified data model.",
      "url": "https://www.faironchain.org/datasets#ethereum",
      "dateModified": "2026-12-17",
      "keywords": ["Ethereum", "ETH", "blockchain", "smart contracts", "cryptocurrency"],
      "creator": {
        "@type": "Organization",
        "name": "FairOnChain",
        "url": "https://www.faironchain.org"
      },
      "distribution": [
        {
          "@type": "DataDownload",
          "name": "Raw data",
          "description": "Raw tables as extracted from the node: CSV files compressed with xz, in one folder per day.",
          "contentUrl": "https://files.deepmining.ch/files/ethereum/raw/",
          "encodingFormat": "application/x-xz",
          "contentSize": "2.6 TB"
        },
        {
          "@type": "DataDownload",
          "name": "Unified data",
          "description": "Tables of the FairOnChain unified data model: CSV files compressed with xz, in one folder per day, and registries of accounts and tokens.",
          "contentUrl": "https://files.deepmining.ch/files/ethereum/unified/",
          "encodingFormat": "application/x-xz",
          "contentSize": "873 GB"
        }
      ],
      "subjectOf": {
        "@type": "CreativeWork",
        "name": "Croissant metadata of the Ethereum dataset",
        "description": "Files, tables and column types in the MLCommons Croissant 1.1 format",
        "encodingFormat": "application/ld+json",
        "url": "https://www.faironchain.org/croissant/ethereum.json"
      },
      "measurementTechnique": "Extraction from our own blockchain nodes through their JSON-RPC interfaces",
      "temporalCoverage": "2015-07-30/..",
      "isAccessibleForFree": true,
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "citation": "N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, SoK: Unified Blockchain Data Structure, 2025 7th International Conference on Blockchain Computing and Applications (BCCA), IEEE, 2025, pp. 310-325, https://doi.org/10.1109/BCCA66705.2025.11229695"
    },
    {
      "@type": "Dataset",
      "name": "Gnosis On-Chain Data",
      "description": "Complete Gnosis Chain data since block 1 (8 October 2018, when the chain launched as xDai Chain), extracted from our own node and updated daily: the same raw tables as Ethereum (CSV, xz), plus unified tables following the FairOnChain unified data model.",
      "url": "https://www.faironchain.org/datasets#gnosis",
      "dateModified": "2026-12-17",
      "keywords": ["Gnosis", "GNO", "blockchain", "cryptocurrency"],
      "creator": {
        "@type": "Organization",
        "name": "FairOnChain",
        "url": "https://www.faironchain.org"
      },
      "distribution": [
        {
          "@type": "DataDownload",
          "name": "Raw data",
          "description": "Raw tables as extracted from the node: CSV files compressed with xz, in one folder per day.",
          "contentUrl": "https://files.deepmining.ch/files/gnosis/raw/",
          "encodingFormat": "application/x-xz",
          "contentSize": "830 GB"
        },
        {
          "@type": "DataDownload",
          "name": "Unified data",
          "description": "Tables of the FairOnChain unified data model: CSV files compressed with xz, in one folder per day, and registries of accounts and tokens.",
          "contentUrl": "https://files.deepmining.ch/files/gnosis/unified/",
          "encodingFormat": "application/x-xz",
          "contentSize": "114 GB"
        }
      ],
      "subjectOf": {
        "@type": "CreativeWork",
        "name": "Croissant metadata of the Gnosis dataset",
        "description": "Files, tables and column types in the MLCommons Croissant 1.1 format",
        "encodingFormat": "application/ld+json",
        "url": "https://www.faironchain.org/croissant/gnosis.json"
      },
      "measurementTechnique": "Extraction from our own blockchain nodes through their JSON-RPC interfaces",
      "temporalCoverage": "2018-10-08/..",
      "isAccessibleForFree": true,
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "citation": "N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, SoK: Unified Blockchain Data Structure, 2025 7th International Conference on Blockchain Computing and Applications (BCCA), IEEE, 2025, pp. 310-325, https://doi.org/10.1109/BCCA66705.2025.11229695"
    },
    {
      "@type": "Dataset",
      "name": "Hoodi Testnet Data",
      "description": "Complete data of Hoodi, the Ethereum testnet for validators and staking that replaced Holesky, since its launch on 17 March 2025, extracted from our own node and updated daily: the same raw tables as Ethereum (CSV, xz), plus unified tables following the FairOnChain unified data model.",
      "url": "https://www.faironchain.org/datasets#hoodi-testnet",
      "dateModified": "2026-12-10",
      "keywords": ["Hoodi", "testnet", "blockchain", "cryptocurrency"],
      "creator": {
        "@type": "Organization",
        "name": "FairOnChain",
        "url": "https://www.faironchain.org"
      },
      "distribution": [
        {
          "@type": "DataDownload",
          "name": "Raw data",
          "description": "Raw tables as extracted from the node: CSV files compressed with xz, in one folder per day.",
          "contentUrl": "https://files.deepmining.ch/files/hoodi/raw/",
          "encodingFormat": "application/x-xz",
          "contentSize": "82 GB"
        },
        {
          "@type": "DataDownload",
          "name": "Unified data",
          "description": "Tables of the FairOnChain unified data model: CSV files compressed with xz, in one folder per day, and registries of accounts and tokens.",
          "contentUrl": "https://files.deepmining.ch/files/hoodi/unified/",
          "encodingFormat": "application/x-xz",
          "contentSize": "22 GB"
        }
      ],
      "subjectOf": {
        "@type": "CreativeWork",
        "name": "Croissant metadata of the Hoodi dataset",
        "description": "Files, tables and column types in the MLCommons Croissant 1.1 format",
        "encodingFormat": "application/ld+json",
        "url": "https://www.faironchain.org/croissant/hoodi.json"
      },
      "measurementTechnique": "Extraction from our own blockchain nodes through their JSON-RPC interfaces",
      "temporalCoverage": "2025-03-17/..",
      "isAccessibleForFree": true,
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "citation": "N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, SoK: Unified Blockchain Data Structure, 2025 7th International Conference on Blockchain Computing and Applications (BCCA), IEEE, 2025, pp. 310-325, https://doi.org/10.1109/BCCA66705.2025.11229695"
    },
    {
      "@type": "Dataset",
      "name": "Holesky Testnet Data",
      "description": "Archive of Holesky, the Ethereum testnet retired in 2025 and replaced by Hoodi: raw data from 28 September 2023 to 9 March 2025 (block 3,420,289), with the same raw tables as Ethereum (CSV, xz). No unified data and no further updates.",
      "url": "https://www.faironchain.org/datasets#holesky-testnet-archived",
      "dateModified": "2025-03-09",
      "keywords": ["Holesky", "Ethereum", "testnet", "blockchain", "cryptocurrency"],
      "creator": {
        "@type": "Organization",
        "name": "FairOnChain",
        "url": "https://www.faironchain.org"
      },
      "distribution": [
        {
          "@type": "DataDownload",
          "name": "Raw data",
          "description": "Raw tables as extracted from the node: CSV files compressed with xz, in one folder per day.",
          "contentUrl": "https://files.deepmining.ch/files/holesky/raw/",
          "encodingFormat": "application/x-xz",
          "contentSize": "90 GB"
        }
      ],
      "subjectOf": {
        "@type": "CreativeWork",
        "name": "Croissant metadata of the Holesky dataset",
        "description": "Files, tables and column types in the MLCommons Croissant 1.1 format",
        "encodingFormat": "application/ld+json",
        "url": "https://www.faironchain.org/croissant/holesky.json"
      },
      "measurementTechnique": "Extraction from our own blockchain nodes through their JSON-RPC interfaces",
      "temporalCoverage": "2023-09-28/2025-03-09",
      "isAccessibleForFree": true,
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "citation": "N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, SoK: Unified Blockchain Data Structure, 2025 7th International Conference on Blockchain Computing and Applications (BCCA), IEEE, 2025, pp. 310-325, https://doi.org/10.1109/BCCA66705.2025.11229695"
    },
    {
      "@type": "Dataset",
      "name": "Open Prices",
      "description": "Crypto-asset prices covering December 2019 to today, read from Ethereum mainnet through our own archive node: Chainlink oracle rounds (ETH, LINK, UNI, AAVE, COMP, USDC and USDT in USD) and the swaps of selected Uniswap, SushiSwap and Curve pools, with the provenance of each row. Historical data were extracted retrospectively; new data are added daily. Plain CSV files with UTC timestamps.",
      "url": "https://www.faironchain.org/datasets#open-prices",
      "sameAs": "https://fair.deepmining.ch/ethereum",
      "dateModified": "2026-12-16",
      "keywords": ["prices", "crypto-asset prices", "Chainlink", "Uniswap", "SushiSwap", "Curve", "DeFi", "Ethereum"],
      "creator": {
        "@type": "Organization",
        "name": "FairOnChain",
        "url": "https://www.faironchain.org"
      },
      "distribution": [
        {
          "@type": "DataDownload",
          "name": "Price files",
          "description": "One CSV file per Chainlink feed and per pool.",
          "contentUrl": "https://files.deepmining.ch/files/ethereum/prices/",
          "encodingFormat": "text/csv",
          "contentSize": "36 GB"
        }
      ],
      "subjectOf": {
        "@type": "CreativeWork",
        "name": "Croissant metadata of the Open Prices dataset",
        "description": "Files, tables and column types in the MLCommons Croissant 1.1 format",
        "encodingFormat": "application/ld+json",
        "url": "https://www.faironchain.org/croissant/prices.json"
      },
      "measurementTechnique": "Chainlink rounds read with eth_call and swap events read with eth_getLogs from our own Ethereum node",
      "temporalCoverage": "2019-12-12/..",
      "isAccessibleForFree": true,
      "license": "https://creativecommons.org/licenses/by-sa/4.0/",
      "citation": "N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, SoK: Unified Blockchain Data Structure, 2025 7th International Conference on Blockchain Computing and Applications (BCCA), IEEE, 2025, pp. 310-325, https://doi.org/10.1109/BCCA66705.2025.11229695"
    }
  ]
}
</script>

<div class="wrapper text-center" markdown="1">

## Blockchain Datasets

FairOnChain publishes **open blockchain datasets** following the [**FAIR principles**](https://www.go-fair.org/fair-principles/){:target="_blank"}. All data is extracted from **our own nodes**, from the first block of each network, and published in two forms: the **raw data**, as extracted from the node, and the **unified data**, which describes Bitcoin and EVM chains with a single data model (see the [data schema](/schema)).

Downloading is free and needs no account. All datasets are published under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/){:target="_blank"} license.

</div>

<div class="wrapper" markdown="1">

| Network | Type | Coverage | Raw data | Unified data | Updates | Size (compressed) |
|---|---|---|---|---|---|---|
| Bitcoin | Mainnet, UTXO model | Since the genesis block, 3 January 2009 | JSON Lines, xz | Yes | Daily | 852 GB raw, 335 GB unified |
| Ethereum | Mainnet, account model (EVM) | Since the first block, 30 July 2015 | CSV, xz | Yes | Daily | 2.6 TB raw, 873 GB unified |
| Gnosis | Mainnet, account model (EVM) | Since block 1, 8 October 2018 (launched as xDai Chain) | CSV, xz | Yes | Daily | 830 GB raw, 114 GB unified |
| Hoodi | Ethereum testnet (EVM) | Since its launch, 17 March 2025 | CSV, xz | Yes | Daily | 82 GB raw, 22 GB unified |
| Holesky | Retired Ethereum testnet (EVM) | 28 September 2023 to 9 March 2025 | CSV, xz | No | Archived, no updates | 90 GB raw |

Sizes measured in December 2026. Extraction runs every day and unification follows it: the newest data usually lag the chain by a few days.

</div>

<div class="blue-bg">
<div class="wrapper text-center" markdown="1">

## Available Datasets

</div>

<div class="wrapper" markdown="1">
<div class="col-1-of-2 text-center" markdown="1">
<img src="/assets/img/datasets/bitcoin.png" alt="Bitcoin" style="width: 120px; height: 120px; margin: 20px auto; display: block;" />

### Bitcoin {#bitcoin}

Raw blocks, transactions with their inputs and outputs, and witness data from our Bitcoin node since the genesis block, plus the unified tables. Updated daily.

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/files/bitcoin/" target="_blank">&nbsp;ACCESS BITCOIN DATA&nbsp;</a></h2>
</div>

<div class="col-1-of-2 text-center" markdown="1">
<img src="/assets/img/datasets/ethereum.png" alt="Ethereum" style="width: 120px; height: 120px; margin: 20px auto; display: block;" />

### Ethereum {#ethereum}

Raw blocks, transactions, traces, logs, native and token (ERC-20, ERC-721) transfers and contract creations since the first block, plus the unified tables. Updated daily.

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/files/ethereum/" target="_blank">&nbsp;ACCESS ETHEREUM DATA&nbsp;</a></h2>
</div>

<div class="col-1-of-2 text-center" markdown="1">
<img src="/assets/img/datasets/gnosis.png" alt="Gnosis" style="width: 120px; height: 120px; margin: 20px auto; display: block;" />

### Gnosis {#gnosis}

The same tables as Ethereum, since block 1 (8 October 2018, when the chain launched as xDai Chain), plus the unified tables. Updated daily.

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/files/gnosis/" target="_blank">&nbsp;ACCESS GNOSIS DATA&nbsp;</a></h2>
</div>

<div class="col-1-of-2 text-center" markdown="1">
<img src="/assets/img/datasets/ethereum.png" alt="Hoodi" style="width: 120px; height: 120px; margin: 20px auto; display: block;" />

### Hoodi Testnet {#hoodi-testnet}

The Ethereum testnet for validators and staking, which replaced Holesky. The same tables as Ethereum since its launch on 17 March 2025, plus the unified tables. Updated daily.

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/files/hoodi/" target="_blank">&nbsp;ACCESS HOODI DATA&nbsp;</a></h2>
</div>

<div class="clearfix"></div>

<div class="col-1-of-2 text-center" markdown="1">
<img src="/assets/img/datasets/ethereum.png" alt="Holesky" style="width: 120px; height: 120px; margin: 20px auto; display: block;" />

### Holesky Testnet (archived) {#holesky-testnet-archived}

The Ethereum testnet retired in 2025 and replaced by Hoodi. Raw data from 28 September 2023 to 9 March 2025 (block 3,420,289). No unified data and no further updates.

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/files/holesky/" target="_blank">&nbsp;ACCESS HOLESKY DATA&nbsp;</a></h2>
</div>
</div>

</div>


<div class="wrapper" markdown="1">

## How the files are organised

- Each network has a folder with a `raw/` and a `unified/` subfolder, then one folder per day, for example `ethereum/raw/2025/11/3/`, `bitcoin/raw/2025/11/01/` or `ethereum/unified/2025/11/01/`. Month and day folders are zero-padded for Bitcoin and for unified data, not for raw EVM data.
- File names give the network, the table and the block range: `ethereum__transactions__23715079_to_23722235.csv.xz` (raw EVM), `blocks_00921683_00921820.json.xz` (raw Bitcoin), `ethereum__abstract_transaction__26488469_to_26495642.csv.xz` (unified).
- Files are compressed with xz, except the account registries (`<network>__abstract_account.csv` in `unified/`), and most tools read them directly: `pandas.read_csv("ethereum__blocks__23715079_to_23722235.csv.xz")`. Raw Bitcoin files hold one JSON object per line: `pandas.read_json(path, lines=True)`.
- Ethereum and Gnosis have a folder named `1970`. It holds block 0 (the genesis block), whose timestamp is 0.
- Every network folder has a `LICENSE.md`. Each `raw/` and `unified/` subfolder, and `ethereum/prices/`, has a `README.md` that lists its tables and columns, for example `ethereum/raw/README.md`. The tables and their columns are also described on the [data schema](/schema) page, and common questions are answered in the [FAQ](/faq).

## How to download

The file server [files.deepmining.ch](https://files.deepmining.ch/){:target="_blank"} is open: no account and no password. In a browser, open a network folder, then download files or whole folders from the web interface, which needs JavaScript.

A script first asks for an anonymous token, then sends it in the `X-Auth` header. `/api/resources/<path>/` lists a folder in JSON, and `/api/raw/<path>` downloads a file:

```bash
TOKEN=$(curl -fsS -X POST https://files.deepmining.ch/api/login -H 'Content-Type: application/json' -d '{}')
curl -fsS -H "X-Auth: $TOKEN" https://files.deepmining.ch/api/resources/ethereum/raw/2025/11/3/
curl -fsS -H "X-Auth: $TOKEN" -O https://files.deepmining.ch/api/raw/ethereum/raw/2025/11/3/ethereum__blocks__23715079_to_23722235.csv.xz
```

Some traffic patterns and address ranges are blocked at the entrance of our servers. If you receive an HTTP 403 error, [write to us](/contact) with the public IP address you use, and we will review the block.

## Machine-readable metadata

Each dataset is described in the [MLCommons Croissant](https://mlcommons.org/croissant/){:target="_blank"} format, which machine-learning tools and AI agents can read: its files, its tables, and the type and meaning of every column. One file per dataset: [Bitcoin](/croissant/bitcoin.json), [Ethereum](/croissant/ethereum.json), [Gnosis](/croissant/gnosis.json), [Hoodi](/croissant/hoodi.json), [Holesky](/croissant/holesky.json) and [Open Prices](/croissant/prices.json).

This page also carries schema.org Dataset metadata, read by search engines such as Google Dataset Search, and [llms.txt](/llms.txt) summarises the site for AI assistants.

## Open Prices {#open-prices}

Open Prices is a companion dataset of crypto-asset prices (ETH, LINK, UNI, AAVE, COMP and stablecoins) covering December 2019 to today, read directly from Ethereum mainnet: Chainlink oracle rounds and swap events of Uniswap, SushiSwap and Curve pools. It is published as plain CSV files with UTC timestamps (36 GB), updated daily, in `ethereum/prices/` on the file server, and documented at [fair.deepmining.ch](https://fair.deepmining.ch/){:target="_blank"}. The same prices are served by the OpenPrice API, documented at [gateway.deepmining.ch/docs](https://gateway.deepmining.ch/docs/){:target="_blank"}; API keys are available on request.

</div>


<div class="wrapper text-center" markdown="1">

## FAIR Principles Implementation

Our datasets are designed following the FAIR principles to ensure maximum usability and reproducibility:

</div>

<div class="wrapper" markdown="1">
<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-search"></span>
### Findable

Every dataset is described with schema.org metadata on this page and in the Croissant format, and every data folder has its own README. Each network has a dedicated folder with a predictable structure and predictable file names.
</div>

<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-unlock"></span>
### Accessible

Datasets are free to download over HTTPS from our public file server, with no account and no password.
</div>

<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-exchange-alt"></span>
### Interoperable

Plain CSV and JSON Lines files, and a unified data model shared by Bitcoin and EVM chains, described on the [data schema](/schema) page.
</div>

<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-recycle"></span>
### Reusable

An open license (CC BY-SA 4.0) and documentation (READMEs, data schema, FAQ) enable researchers and developers to reuse our datasets for various applications and analyses.
</div>
</div>


<div class="wrapper text-center" markdown="1">

## License & Citation

All our datasets are published under the [Creative Commons Attribution-ShareAlike 4.0 International license (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/){:target="_blank"}. You may share and adapt them, including for commercial purposes, as long as you give appropriate credit and distribute your adaptations under the same license.

If you use our datasets, please cite:

N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli, "SoK: Unified Blockchain Data Structure", in _2025 7th International Conference on Blockchain Computing and Applications (BCCA)_, IEEE, 2025, pp. 310–325, doi:[10.1109/BCCA66705.2025.11229695](https://doi.org/10.1109/BCCA66705.2025.11229695){:target="_blank"}.

A BibTeX entry is available on the [publications](/publications) page.

<br/>

### Collaborate with us

Are you using these datasets, or planning to? We would like to hear about your work and to explore joint research, new networks or open tools: see [how to collaborate](/contact#collaborate).

</div>


<div class="blue-bg">
<div class="wrapper text-center" markdown="1">

## Data Collection & Updates

All blockchain data is collected from **our own dedicated nodes** that we host and maintain. This ensures:

<ul style="list-style-position: inside; padding-left: 0;">
<li><strong>Data Integrity</strong>: Direct access to blockchain networks without third-party intermediaries</li>
<li><strong>Reliability</strong>: Continuous monitoring and maintenance of our infrastructure</li>
<li><strong>Freshness</strong>: Extraction runs every day; the newest data usually lag the chain by a few days</li>
<li><strong>Completeness</strong>: Full history from the first block of each network (for Holesky, until the network was retired)</li>
</ul>

<br/>

### Additional Resources

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/" target="_blank">&nbsp;FILE BROWSER - ALL DATASETS&nbsp;</a></h2>

<h2 class="white-bg"><a class="blue" href="/schema">&nbsp;DATA SCHEMA&nbsp;</a></h2>

<h2 class="white-bg"><a class="blue" href="/faq">&nbsp;FAQ&nbsp;</a></h2>

<h2 class="white-bg"><a class="blue" href="https://fair.deepmining.ch/" target="_blank">&nbsp;OPEN PRICES DATASETS&nbsp;</a></h2>

</div>
</div>

{% include partners.html %}
