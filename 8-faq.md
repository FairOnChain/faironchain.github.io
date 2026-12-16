---
layout: page
title: FairOnChain<br/> FAQ
description: "Frequently asked questions about the FairOnChain blockchain datasets: coverage, raw and unified data, formats, metadata, download, license and citation."
permalink: /faq
hero_video: "/assets/video/globe.mp4"
footer_menu: faq
faq:
  - q: What is FairOnChain?
    a: >-
      FairOnChain is a European research project of the CHIST-ERA call for Open & Re-usable Research Data and Software (ORD).
      It builds an open infrastructure for blockchain data that follows the FAIR principles, and publishes free blockchain datasets extracted from its own nodes.
      The consortium brings together EPFL, HEG Geneva (HES-SO), CREST and Blockchain@X at Institut Polytechnique de Paris, and Imperial College London.
  - q: Which blockchains are covered, and since when?
    a: >-
      Bitcoin since the genesis block (3 January 2009), Ethereum since its first block (30 July 2015),
      Gnosis since block 1 (8 October 2018, when it launched as xDai Chain) and the Hoodi testnet since its launch (17 March 2025).
      These four networks are updated daily. An archive of the retired Holesky testnet covers 28 September 2023 to 9 March 2025.
  - q: What is the difference between raw and unified data?
    a: >-
      Raw data is the data as extracted from the node: blocks, transactions, traces, logs, native and token transfers and contract creations for EVM networks;
      blocks, transactions with their inputs and outputs, and witness data for Bitcoin.
      Unified data describes every network with the same tables (blocks, transactions, token transfers, fees, accounts and tokens),
      following the unified data model of the paper "SoK: Unified Blockchain Data Structure". The tables are described on the [data schema](/schema) page.
  - q: In which format are the files, and how do I read them?
    a: >-
      Raw EVM data and unified data are CSV files; raw Bitcoin data is JSON Lines (one JSON object per line).
      All files are compressed with xz, except the account registries (`<network>__abstract_account.csv`), and most tools read them directly, for example `pandas.read_csv(path)` or `pandas.read_json(path, lines=True)`.
      Amounts are exact integers in the smallest unit (satoshi, wei): read them as strings or arbitrary-precision integers.
  - q: Is there machine-readable metadata?
    a: >-
      Yes. Each dataset is described in the MLCommons Croissant format, with its files, its tables and the type of every column:
      [bitcoin.json](/croissant/bitcoin.json), [ethereum.json](/croissant/ethereum.json), [gnosis.json](/croissant/gnosis.json),
      [hoodi.json](/croissant/hoodi.json), [holesky.json](/croissant/holesky.json) and [prices.json](/croissant/prices.json).
      The [datasets](/datasets) page also carries schema.org Dataset metadata, and [llms.txt](/llms.txt) summarises the site for AI assistants.
  - q: How do I download the data?
    a: >-
      The file server files.deepmining.ch is open, with no account and no password. In a browser, open a network folder and download files from the web interface.
      A script first gets an anonymous token with `POST https://files.deepmining.ch/api/login` and an empty JSON body, then sends it in the `X-Auth` header:
      `GET /api/resources/<path>/` lists a folder and `GET /api/raw/<path>` downloads a file. Examples are on the [datasets](/datasets) page.
  - q: I get an HTTP 403 error. What should I do?
    a: >-
      Some traffic patterns and address ranges are blocked at the entrance of our servers.
      [Write to us](/contact) with the public IP address you use and the name of your organisation, and we will review the block.
  - q: How often are the datasets updated?
    a: >-
      Extraction runs every day and unification follows it. The newest data usually lag the chain by a few days.
      The Holesky archive is no longer updated.
  - q: Why is there a folder named 1970?
    a: >-
      Ethereum and Gnosis have a folder named `1970`. It holds block 0 (the genesis block), whose timestamp is 0, that is 1 January 1970.
  - q: Can I use the data for commercial purposes?
    a: >-
      Yes. The datasets are published under the Creative Commons Attribution-ShareAlike 4.0 International license (CC BY-SA 4.0).
      You may share and adapt them, including for commercial purposes, as long as you give appropriate credit
      and distribute your adaptations of the data under the same license.
  - q: How do I cite the datasets?
    a: >-
      Please cite: N. Tovanich, M. I. Sas, C. Lebrun, M. Thadthapong, W. J. Knottenbelt, A. Gaudinat and M. Mattavelli,
      "SoK: Unified Blockchain Data Structure", in 2025 7th International Conference on Blockchain Computing and Applications (BCCA),
      IEEE, 2025, pp. 310–325, doi:10.1109/BCCA66705.2025.11229695. A BibTeX entry is on the [publications](/publications) page.
  - q: What is Open Prices?
    a: >-
      Open Prices is a companion dataset of crypto-asset prices (ETH, LINK, UNI, AAVE, COMP and stablecoins), read directly from Ethereum mainnet:
      Chainlink oracle rounds and swap events of Uniswap, SushiSwap and Curve pools. It is published as CSV files updated daily,
      under the same license and citation, and documented at [fair.deepmining.ch](https://fair.deepmining.ch/).
  - q: Is there an API?
    a: >-
      The Open Prices data is served by the OpenPrice API through our gateway, gateway.deepmining.ch. The API needs a key, available on request.
      The documentation is at [gateway.deepmining.ch/docs](https://gateway.deepmining.ch/docs/) and the OpenAPI specification at
      [gateway.deepmining.ch/api-docs.json](https://gateway.deepmining.ch/api-docs.json).
  - q: How can I collaborate with FairOnChain?
    a: >-
      We welcome researchers, developers and institutions who want to use our datasets in their research, test the unified data model or extend it to other blockchains,
      build open tools on top of the data, or prepare a joint project.
      [Write to us](/contact#collaborate) and tell us who you are and what you have in mind.
  - q: How can I contact the FairOnChain team?
    a: >-
      Write to `faironchain [at] listes.epfl.ch`, as shown on the [contact](/contact) page.
---

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
  {%- for item in page.faq %}
    {
      "@type": "Question",
      "name": {{ item.q | jsonify }},
      "acceptedAnswer": {
        "@type": "Answer",
        "text": {{ item.a | markdownify | strip_html | replace: "&lt;", "<" | replace: "&gt;", ">" | replace: "&quot;", '"' | replace: "&amp;", "&" | normalize_whitespace | strip | jsonify }}
      }
    }{% unless forloop.last %},{% endunless %}
  {%- endfor %}
  ]
}
</script>

<div class="wrapper" markdown="1">

{% for item in page.faq %}
### {{ item.q }}

{{ item.a }}

{% endfor %}

</div>
