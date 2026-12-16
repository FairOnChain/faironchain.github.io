---
layout: page
title: FairOnChain
menu: home
permalink: /
subtitle: Fair and modular blockchain data infrastructure for open science and society
description: "FairOnChain: a European CHIST-ERA project building FAIR blockchain data infrastructure, with open datasets for Bitcoin, Ethereum, Gnosis and testnets."
hero_video: "/assets/video/grid.mp4"
logo_img: /assets/img/faironchain-white.png

---

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ResearchProject",
  "name": "FairOnChain",
  "url": "https://www.faironchain.org/",
  "logo": "https://www.faironchain.org/assets/img/faironchain.png",
  "description": "European CHIST-ERA research project building an open, FAIR blockchain data infrastructure, with free datasets for Bitcoin, Ethereum, Gnosis and Ethereum testnets extracted from its own nodes.",
  "sameAs": ["https://github.com/FairOnChain"],
  "funder": [
    {"@type": "Organization", "name": "CHIST-ERA", "url": "https://www.chistera.eu/"},
    {"@type": "Organization", "name": "Swiss National Science Foundation", "url": "https://www.snf.ch/en"},
    {"@type": "Organization", "name": "Agence Nationale de la Recherche", "url": "https://anr.fr/"},
    {"@type": "Organization", "name": "UK Research and Innovation", "url": "https://www.ukri.org/"}
  ],
  "member": [
    {"@type": "Organization", "name": "École Polytechnique Fédérale de Lausanne (EPFL)", "url": "https://www.epfl.ch/"},
    {"@type": "Organization", "name": "Haute École de Gestion de Genève (HEG)", "url": "https://www.hesge.ch/heg/"},
    {"@type": "Organization", "name": "HES-SO University of Applied Sciences and Arts Western Switzerland", "url": "https://www.hes-so.ch/en"},
    {"@type": "Organization", "name": "Institut Polytechnique de Paris", "url": "https://www.ip-paris.fr/"},
    {"@type": "Organization", "name": "CREST", "url": "https://crest.science/"},
    {"@type": "Organization", "name": "Blockchain@X", "url": "https://blockchain-polytechnique.com/"},
    {"@type": "Organization", "name": "Imperial College London", "url": "https://www.imperial.ac.uk/"}
  ],
  "subjectOf": {
    "@type": "ScholarlyArticle",
    "name": "SoK: Unified Blockchain Data Structure",
    "url": "https://doi.org/10.1109/BCCA66705.2025.11229695"
  }
}
</script>

<div class="wrapper text-center" markdown="1">
FairOnChain is an ambitious European collaboration aiming to develop a publicly accessible infrastructure that enables easy access and searchability of **blockchain data** in accordance with the [**FAIR** principles of open science](https://www.go-fair.org/fair-principles/){:target="_blank"}. This infrastructure aims to promote complete transparency and reproducibility of scientific analysis results in the blockchain field, thereby facilitating the growth and collaboration of new and existing applications.

In practice, FairOnChain publishes free blockchain datasets extracted from its own nodes: the full raw data and a [unified data model](/schema) for **Bitcoin** (since 2009), **Ethereum** (since 2015), **Gnosis** (since 2018) and the **Hoodi** testnet, updated daily, plus an archive of the retired **Holesky** testnet. All datasets are published under the CC BY-SA 4.0 license. See the [datasets](/datasets), the [FAQ](/faq) and the [publications](/publications).

This project is based upon participation in the CHIST-ERA 2022 call for <a href="https://www.chistera.eu/call-ord-announcement" target="_blank">Open & Re-usable Research Data and Software (ORD)</a>.
</div>


<div class="wrapper">
  <video controls width="100%" poster="/assets/video/placeholder.png">
    <source src="https://media.githubusercontent.com/media/FairOnChain/faironchain.github.io/main/assets/video/FairOnChain.mp4" type="video/mp4" />
  </video>
</div>


<div class="blue-bg">
<div class="wrapper text-center" markdown="1">

Datasets for **Bitcoin**, **Ethereum**, **Gnosis**, **Hoodi** and **Holesky** are available on our public server.

<br/>

<h2 class="white-bg"><a class="blue" href="https://files.deepmining.ch/" target="_blank">&nbsp;FULL ON-CHAIN DATASETS&nbsp;</a></h2>

<h2 class="white-bg"><a class="blue" href="https://fair.deepmining.ch/" target="_blank">&nbsp;OPEN PRICES DATASETS&nbsp;</a></h2>

</div>
</div>


<div class="wrapper" markdown="1">
<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-compass"></span>
### *F*indable
Metadata and data should be easy to find for both humans and computers. Machine-readable metadata are essential for automatic discovery of datasets and services.
</div>

<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-universal-access"></span>
### *A*ccessible
Once the users finds the required data, they need to know how they can be accessed, possibly including authentication and authorisation.
</div>

<div class="col-1-of-2 text-center" markdown="1">
<!-- span class="la la-project-diagram"></span -->
<!-- span class="la la-plug"></span -->
<span class="la la-handshake"></span>
### *I*nteroperable
The data usually need to be integrated with other data. In addition, the data need to interoperate with applications or workflows for analysis, storage, and processing.
</div>

<div class="col-1-of-2 text-center" markdown="1">
<span class="la la-recycle"></span>
### *R*eusable
The ultimate goal of FAIR is to optimise the reuse of data. To achieve this, metadata and data should be well-described so that they can be replicated and/or combined in different settings.
</div>
</div>


<div class="blue-bg">
<div class="wrapper text-center" markdown="1">
## Motivation

Blockchains are built on a distributed network of computers collaborating to create a robust
data store with high integrity.
At the core, blockchains operate on transparent ledgers that store transactions.

Distributed ledgers, on their own, don’t always offer consistent, indexed, and user-friendly representations. 
Each blockchain is tailored to **specific use-case requirements**.
This can make accessing and interpreting information a daunting task.

FairOnChain aims to address this problem by creating an **open** infrastructure to **access**, **analyse** and **visualise** blockchain data following principles of open science.
</div>
</div>


<div class="wrapper text-center" markdown="1">
## Collaborate with us

Are you working with blockchain data? We welcome researchers, developers and institutions who want to use our datasets in their research, extend the unified data model, build open tools or prepare a joint project.

<br/>

<h2 class="white-bg"><a class="blue" href="/contact#collaborate">&nbsp;GET IN TOUCH&nbsp;</a></h2>

</div>

{% include partners.html %}
