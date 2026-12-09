---
layout: page
title: FairOnChain<br/> Data schema
description: "Tables and columns of the FairOnChain datasets: raw Bitcoin and EVM data and the unified data model (schema versions 1 and 2) shared by all networks."
permalink: /schema
hero_video: "/assets/video/net.mp4"
footer_menu: data schema
---

<div class="wrapper" markdown="1">

## Two layers: raw and unified

Each network of the [FairOnChain datasets](/datasets) is published in two forms:

- **Raw data** (`<network>/raw/`): the data as extracted from our own nodes, one file per table and per block range. The EVM networks (Ethereum, Gnosis, Hoodi, Holesky) share the same raw tables; Bitcoin has its own.
- **Unified data** (`<network>/unified/`): the same activity expressed in one data model for UTXO chains (Bitcoin) and account-based chains (EVM), following the paper [SoK: Unified Blockchain Data Structure](/publications). Holesky has no unified data.

The same tables and columns, with their types, are also available in machine-readable form as [Croissant metadata](/datasets#machine-readable-metadata).

**Amounts are exact integers** in the smallest unit of the native token or token: satoshi for BTC, wei for ETH, base units for tokens. Read them as strings or arbitrary-precision integers: many values overflow 64-bit integers and lose precision as floating-point numbers.

## Raw EVM data (Ethereum, Gnosis, Hoodi, Holesky)

CSV files compressed with xz, named `<network>__<table>__<first_block>_to_<last_block>.csv.xz`, in one folder per day (`<network>/raw/<year>/<month>/<day>/`).

| Table | Content | Columns |
|---|---|---|
| `blocks` | Block headers | `block_hash`, `parent_hash`, `uncles_hash`, `author`, `state_root`, `transactions_root`, `receipts_root`, `block_number`, `gas_used`, `gas_limit`, `extra_data`, `logs_bloom`, `timestamp`, `difficulty`, `total_difficulty_binary`, `total_difficulty_string`, `total_difficulty_f64`, `size`, `mix_hash`, `nonce`, `base_fee_per_gas`, `withdrawals_root`, `chain_id` |
| `transactions` | Transactions with gas details and status | `block_number`, `transaction_index`, `transaction_hash`, `nonce`, `from_address`, `to_address`, `value_binary`, `value_string`, `value_f64`, `input`, `gas_limit`, `gas_used`, `gas_price`, `transaction_type`, `max_priority_fee_per_gas`, `max_fee_per_gas`, `success`, `n_input_bytes`, `n_input_zero_bytes`, `n_input_nonzero_bytes`, `n_rlp_bytes`, `block_hash`, `timestamp`, `r`, `s`, `v`, `chain_id`; recent files add `blob_gas_used` and `blob_gas_price`, and some files produced since late October 2026 also add `receipt_success` and `execution_outcome_source` |
| `traces` | Execution traces: calls, contract creations, rewards | `action_from`, `action_to`, `action_value`, `action_gas`, `action_input`, `action_call_type`, `action_init`, `action_reward_type`, `action_type`, `result_gas_used`, `result_output`, `result_code`, `result_address`, `trace_address`, `subtraces`, `transaction_index`, `transaction_hash`, `block_number`, `block_hash`, `error`, `chain_id` |
| `logs` | Event logs | `block_number`, `block_hash`, `transaction_index`, `log_index`, `transaction_hash`, `address`, `topic0`, `topic1`, `topic2`, `topic3`, `data`, `n_data_bytes`, `chain_id` |
| `native_transfers` | Transfers of the native token (ETH, xDAI), extracted from traces | Up to October 2026: `block_number`, `block_hash`, `transaction_index`, `transfer_index`, `transaction_hash`, `from_address`, `to_address`, `value_binary`, `value_string`, `value_f64`, `chain_id`. Since November 2026: `schema_version`, `chain_id`, `block_number`, `block_hash`, `transaction_hash`, `event_sid`, `source_kind`, `source_index`, `event_type`, `trace_address`, `reward_type`, `from_address`, `to_address`, `value_string` |
| `erc20_transfers` | ERC-20 `Transfer` events decoded from logs | `block_number`, `block_hash`, `transaction_index`, `log_index`, `transaction_hash`, `erc20`, `from_address`, `to_address`, `value_binary`, `value_string`, `value_f64`, `chain_id` |
| `erc721_transfers` | ERC-721 (NFT) `Transfer` events decoded from logs | `block_number`, `block_hash`, `transaction_index`, `log_index`, `transaction_hash`, `erc20`, `from_address`, `to_address`, `token_id_binary`, `token_id_string`, `token_id_f64`, `chain_id` |
| `contracts` | Contract creations | `block_number`, `block_hash`, `create_index`, `transaction_hash`, `contract_address`, `deployer`, `factory`, `init_code`, `code`, `init_code_hash`, `n_init_code_bytes`, `n_code_bytes`, `code_hash`, `chain_id` |

- Columns ending in `_binary`, `_string` and `_f64` hold the same value as raw bytes, as an exact decimal string and as an approximate floating-point number. Use `_string` for exact amounts.
- In `erc20_transfers` and `erc721_transfers`, the column `erc20` holds the address of the token contract.

## Raw Bitcoin data

JSON Lines files (one JSON object per line) compressed with xz, named `<table>_<first_height>_<last_height>.json.xz`, in one folder per day (`bitcoin/raw/<year>/<month>/<day>/`). Values are in satoshi.

| Table | Content | Fields |
|---|---|---|
| `blocks` | Block headers | `hash`, `size`, `stripped_size`, `weight`, `number`, `version`, `merkle_root`, `timestamp`, `nonce`, `bits`, `coinbase_param`, `transaction_count` |
| `transactions` | Transactions as returned by the node | Same fields as `enriched_transactions`, but the spent inputs have no value, type or addresses |
| `enriched_transactions` | Transactions with their inputs and outputs | `hash`, `size`, `virtual_size`, `version`, `lock_time`, `block_number`, `block_hash`, `block_timestamp`, `is_coinbase`, `index`, `inputs`, `outputs`, `input_count`, `output_count`, `input_value`, `output_value`, `fee` |
| `witness` | Segregated witness items, one row per item | `block_hash`, `height`, `block_time`, `block_time_iso`, `txid`, `vin`, `witness_index`, `witness_item_hex` |

Each element of `inputs` has `index`, `spent_transaction_hash`, `spent_output_index`, `script_asm`, `script_hex`, `sequence`, `required_signatures`, `type`, `addresses` and `value`. Each element of `outputs` has `index`, `script_asm`, `script_hex`, `required_signatures`, `type`, `addresses` and `value`. In recent files, each input and output also carries its account identity: `identity_version`, `script_pub_key_hex`, `script_hash`, `script_type`, `identity_kind`, `account_identity`, `canonical_address` and `legacy_script_alias` (and `prevout_script_hex` for inputs).

## Unified data

The unified data follows the model of the [SoK paper](/publications): every network is described by the same tables of blocks, transactions and token transfers, where the native coin (BTC, ETH, xDAI) is treated as a token. CSV files compressed with xz, in one folder per day (`<network>/unified/<year>/<month>/<day>/`), named `<network>__<table>__<first_block>_to_<last_block>.csv.xz`.

### Registries

Each `<network>/unified/` folder also holds registries that the daily tables refer to:

| File | Columns |
|---|---|
| `abstract_ledger.csv.xz` (one row per network) | `ledger_sid`, `protocol_name`, `chain_id`, `network_name`, `is_mainnet`, `model_type` |
| `<network>__abstract_account.csv` | `account_sid`, `address`, `type`, `create_time`, `last_active`, `creator_address`, `label`, `ledger_sid` |
| `<network>__abstract_token.csv.xz` | `token_sid`, `token_address`, `token_id`, `token_symbol`, `token_standard`, `token_decimals`, `ledger_sid` |
| `<network>__registry_coverage.json` | Block ranges covered by the registries |

### Schema versions

The daily folders use two schema versions. A folder in version 2 contains a completion receipt (`.faironchain-complete.json` for EVM networks, `.btc-unified-complete.json` for Bitcoin), and its tables, except the Bitcoin block table, have a `schema_version` column equal to 2. Folders without a receipt use version 1. The EVM networks switched to version 2 in late October 2026.

**Version 1** (three tables):

| Table | Columns |
|---|---|
| `abstract_block` | `block_sid`, `block_number`, `timestamp`, `block_hash`, `parent_hash`, `ledger_sid` |
| `abstract_transaction` | `tx_sid`, `tx_hash`, `block_sid`, `tx_index`, `tx_fees`, `tx_signer`, `ledger_sid` |
| `abstract_token_transfer` | `transfer_sid`, `transfer_index`, `amount`, `category`, `tx_sid`, `spender_address_sid`, `receiver_address_sid`, `token_sid` |

**Version 2, EVM networks** (six tables):

| Table | Columns |
|---|---|
| `abstract_block` | `block_sid`, `block_number`, `timestamp`, `block_hash`, `parent_hash`, `ledger_sid`, `schema_version`, `beneficiary_address_sid`, `base_fee_per_gas` |
| `abstract_transaction` | `tx_sid`, `tx_hash`, `block_sid`, `tx_index`, `tx_fees`, `tx_signer`, `ledger_sid`, `schema_version`, `success` |
| `abstract_token_transfer` | `transfer_sid`, `transfer_index`, `amount`, `category`, `tx_sid`, `spender_address_sid`, `receiver_address_sid`, `token_sid`, `schema_version`, `event_sid`, `block_sid`, `block_hash`, `source_kind`, `source_index`, `event_type` |
| `abstract_event` | `event_sid`, `schema_version`, `block_sid`, `block_hash`, `tx_sid`, `event_type`, `source_kind`, `source_index`, `reward_type`, `from_address_sid`, `to_address_sid`, `amount`, `token_sid` |
| `abstract_fee` | `fee_sid`, `tx_sid`, `block_sid`, `schema_version`, `payer_address_sid`, `beneficiary_address_sid`, `token_sid`, `execution_fee`, `base_burn`, `beneficiary_tip`, `blob_burn`, `total_fee`, `fee_rule` |
| `abstract_fee_movement` | Same columns as `abstract_token_transfer` |

**Version 2, Bitcoin** (four tables):

| Table | Columns |
|---|---|
| `abstract_block` | `block_sid`, `block_number`, `timestamp`, `block_hash`, `parent_hash`, `ledger_sid` |
| `abstract_transaction` | `tx_sid`, `tx_hash`, `block_sid`, `tx_index`, `tx_fees`, `tx_signer`, `ledger_sid`, `schema_version`, `legacy_tx_sid` |
| `abstract_token_transfer` | `transfer_sid`, `transfer_index`, `amount`, `category`, `tx_sid`, `spender_address_sid`, `receiver_address_sid`, `token_sid`, `schema_version`, `legacy_transfer_sid`, `event_sid`, `block_sid`, `block_hash`, `spender_kind`, `receiver_kind`, `prevout_tx_hash`, `prevout_index`, `script_pub_key_hex`, `provably_unspendable` |
| `abstract_account_identity` | `account_sid`, `identity_kind`, `canonical_address`, `script_hash`, `script_pub_key_hex`, `script_type`, `legacy_script_alias`, `schema_version`, `ledger_sid` |

The Bitcoin folder also holds `utxo_inputs/` and `utxo_outputs/`: Parquet files of transaction inputs and outputs, one file per day, partitioned by the first two hexadecimal characters of the transaction hash (`tx_prefix=00`, `tx_prefix=01`, and so on).

### Identifiers in version 2

- Event identifiers start with the block and the transaction: `v2:<chain_id>:<block_hash>:tx:<tx_hash>`. In Bitcoin this is also the transaction identifier (`tx_sid`), which keeps apart the historical transactions that share the same hash; in EVM networks, `tx_sid` is `<chain_id>_<tx_hash>`.
- Bitcoin input and output events add `:vin:<index>` or `:vout:<index>`.
- EVM native transfers add `:native:<trace_path>` (the root call is `root`), token transfers add `:log:<original_log_index>`, and block rewards use `v2:<chain_id>:<block_hash>:reward:<reward_payload_hash>:<occurrence>`.
- Each movement has two legs, marked by a `:w` or `:d` suffix.
- `legacy_tx_sid` and `legacy_transfer_sid` keep the version 1 identifiers for compatibility; they are not unique keys.

### Rules applied in version 2

**EVM networks**

- Failed transactions are kept and still pay their fees. Native transfers are counted only when their call and every parent call succeeded.
- The values shown by `DELEGATECALL`, `CALLCODE` and `STATICCALL` are not counted as transfers.
- Fees are split in `abstract_fee`: before the London upgrade, the whole fee goes to the block beneficiary; after it, the base fee is burnt and the tip goes to the beneficiary. London is block 12,965,000 on Ethereum and block 19,040,000 on Gnosis, and active from genesis on Hoodi and Holesky. Blob fees are burnt.
- `abstract_token_transfer` holds ordinary transfers, token transfers and block rewards; fee payments are in `abstract_fee_movement`. To compute balances, combine the two tables once, without also subtracting `tx_fees` or `total_fee`.

**Bitcoin**

- Addresses are validated (checksum and network). An output without a standard address gets the account identity `script:<sha256 of the locking script>`; it is still a valid receiver, not a burn.
- `OP_RETURN` outputs are marked as unspendable, and the genesis output keeps `provably_unspendable=true`.
- The fee of a transaction always equals its inputs minus its outputs.

**Validation and scope**

- Use only version 2 folders that contain a valid completion receipt: it lists the schema version, the hashes and the row counts of every table. Older version 1 folders are kept as they are and are not certified by this validation.
- The unified data covers the execution layer only. Consensus-layer data (Beacon withdrawals, validator rewards and penalties) is not included, so the data does not give complete account balances or token supplies.

</div>
