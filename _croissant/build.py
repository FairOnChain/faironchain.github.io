#!/usr/bin/env python3
"""Build the Croissant metadata files of the FairOnChain datasets.

Croissant (https://mlcommons.org/croissant/) is a JSON-LD format that describes
a dataset, its files and the columns of its tables. This script writes one file
per dataset in croissant/. Run it from the repository root after a change of
tables or columns:

    python3 _croissant/build.py

The daily cron job (update_date_modified) only changes the dateModified values,
and this script keeps the values already in croissant/.
The column lists were read from the files on the server in December 2026.
"""

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "croissant"
SITE = "https://www.faironchain.org"
FILES = "https://files.deepmining.ch/files"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"

CONTEXT = {
    "@language": "en",
    "@vocab": "https://schema.org/",
    "arrayShape": "cr:arrayShape",
    "citeAs": "cr:citeAs",
    "column": "cr:column",
    "conformsTo": "dct:conformsTo",
    "containedIn": "cr:containedIn",
    "cr": "http://mlcommons.org/croissant/",
    "rai": "http://mlcommons.org/croissant/RAI/",
    "data": {"@id": "cr:data", "@type": "@json"},
    "dataType": {"@id": "cr:dataType", "@type": "@vocab"},
    "dct": "http://purl.org/dc/terms/",
    "equivalentProperty": "cr:equivalentProperty",
    "examples": {"@id": "cr:examples", "@type": "@json"},
    "extract": "cr:extract",
    "field": "cr:field",
    "fileProperty": "cr:fileProperty",
    "fileObject": "cr:fileObject",
    "fileSet": "cr:fileSet",
    "format": "cr:format",
    "includes": "cr:includes",
    "isArray": "cr:isArray",
    "isLiveDataset": "cr:isLiveDataset",
    "jsonPath": "cr:jsonPath",
    "key": "cr:key",
    "md5": "cr:md5",
    "parentField": "cr:parentField",
    "path": "cr:path",
    "recordSet": "cr:recordSet",
    "references": "cr:references",
    "regex": "cr:regex",
    "repeated": "cr:repeated",
    "replace": "cr:replace",
    "samplingRate": "cr:samplingRate",
    "sc": "https://schema.org/",
    "separator": "cr:separator",
    "source": "cr:source",
    "subField": "cr:subField",
    "transform": "cr:transform",
}

CITE_AS = (
    "@inproceedings{tovanich2025sok, author = {Tovanich, Natkamon and Sas, Madalina I. and "
    "Lebrun, Christophe and Thadthapong, Munthitra and Knottenbelt, William J. and "
    "Gaudinat, Arnaud and Mattavelli, Marco}, title = {{SoK}: Unified Blockchain Data Structure}, "
    "booktitle = {2025 7th International Conference on Blockchain Computing and Applications (BCCA)}, "
    "publisher = {IEEE}, year = {2025}, pages = {310--325}, doi = {10.1109/BCCA66705.2025.11229695}}"
)

ORG = {"@type": "Organization", "name": "FairOnChain", "url": SITE}

T, I, F, B, D = "sc:Text", "sc:Integer", "sc:Float", "sc:Boolean", "sc:DateTime"

# Exact amounts can exceed 64-bit integers: they are typed as text.
AMOUNT = "exact integer written in decimal; read it as a string or an arbitrary-precision integer"

# Columns shared by several tables: (type, description).
EVM = {
    "block_number": (I, "Block number (height)"),
    "block_hash": (T, "Block hash (hex)"),
    "transaction_index": (I, "Position of the transaction in its block"),
    "transaction_hash": (T, "Transaction hash (hex)"),
    "log_index": (I, "Position of the log in its block"),
    "from_address": (T, "Sender address"),
    "to_address": (T, "Recipient address"),
    "chain_id": (I, "Chain id (1 Ethereum, 100 Gnosis, 560048 Hoodi, 17000 Holesky)"),
    "timestamp": (I, "Block time, Unix time in seconds"),
    "value_binary": (T, "Amount as raw big-endian bytes (hex)"),
    "value_string": (T, "Amount in the smallest unit (wei for the native token), " + AMOUNT),
    "value_f64": (F, "Amount as an approximate floating-point number"),
}

EVM_RAW = {
    "blocks": ("Block headers", [
        ("block_hash", None), ("parent_hash", (T, "Hash of the parent block")),
        ("uncles_hash", (T, "Hash of the list of uncle (ommer) blocks")),
        ("author", (T, "Block beneficiary: the miner before the Merge, the fee recipient after it")),
        ("state_root", (T, "Root of the state trie")), ("transactions_root", (T, "Root of the transactions trie")),
        ("receipts_root", (T, "Root of the receipts trie")), ("block_number", None),
        ("gas_used", (I, "Gas used by all transactions of the block")), ("gas_limit", (I, "Gas limit of the block")),
        ("extra_data", (T, "Extra data set by the block producer (hex)")), ("logs_bloom", (T, "Bloom filter of the block logs (hex)")),
        ("timestamp", None), ("difficulty", (I, "Proof-of-work difficulty (0 after the Merge)")),
        ("total_difficulty_binary", (T, "Total difficulty up to this block, as raw bytes (hex); empty in recent files")),
        ("total_difficulty_string", (T, "Total difficulty up to this block, " + AMOUNT + "; empty in recent files")),
        ("total_difficulty_f64", (F, "Total difficulty up to this block, approximate; empty in recent files")),
        ("size", (I, "Block size in bytes")), ("mix_hash", (T, "Mix hash (proof of work) or RANDAO value (proof of stake)")),
        ("nonce", (T, "Proof-of-work nonce (hex)")),
        ("base_fee_per_gas", (I, "Base fee per gas in wei (EIP-1559, empty before the London upgrade)")),
        ("withdrawals_root", (T, "Root of the withdrawals trie (empty before the Shanghai upgrade)")), ("chain_id", None),
    ]),
    "transactions": ("Transactions with gas details and status", [
        ("block_number", None), ("transaction_index", None), ("transaction_hash", None),
        ("nonce", (I, "Sender nonce")), ("from_address", None), ("to_address", (T, "Recipient address (empty for a contract creation)")),
        ("value_binary", None), ("value_string", None), ("value_f64", None), ("input", (T, "Call data (hex)")),
        ("gas_limit", (I, "Gas limit of the transaction")), ("gas_used", (I, "Gas used by the transaction")),
        ("gas_price", (I, "Effective gas price in wei")),
        ("transaction_type", (I, "Transaction type (0 legacy, 1 EIP-2930, 2 EIP-1559, 3 blob, 4 EIP-7702)")),
        ("max_priority_fee_per_gas", (I, "Maximum priority fee per gas in wei (EIP-1559)")),
        ("max_fee_per_gas", (I, "Maximum fee per gas in wei (EIP-1559)")),
        ("success", (B, "Whether the transaction succeeded")),
        ("n_input_bytes", (I, "Size of the call data in bytes")), ("n_input_zero_bytes", (I, "Number of zero bytes in the call data")),
        ("n_input_nonzero_bytes", (I, "Number of non-zero bytes in the call data")),
        ("n_rlp_bytes", (I, "Size of the RLP-encoded transaction in bytes")),
        ("block_hash", None), ("timestamp", None),
        ("r", (T, "Signature value r (hex)")), ("s", (T, "Signature value s (hex)")), ("v", (I, "Signature value v")),
        ("chain_id", None),
        ("blob_gas_used", (I, "Blob gas used (EIP-4844); only in recent files")),
        ("blob_gas_price", (I, "Blob gas price in wei (EIP-4844); only in recent files")),
        ("receipt_success", (B, "Status from the transaction receipt; only in files produced since late October 2026")),
        ("execution_outcome_source", (T, "Source of the success flag; only in files produced since late October 2026")),
    ]),
    "traces": ("Execution traces: calls, contract creations and block rewards", [
        ("action_from", (T, "Caller address")), ("action_to", (T, "Called address")),
        ("action_value", (T, "Value sent with the call in wei, " + AMOUNT)),
        ("action_gas", (I, "Gas given to the call")), ("action_input", (T, "Call data (hex)")),
        ("action_call_type", (T, "call, delegatecall, staticcall or callcode")),
        ("action_init", (T, "Init code of a contract creation (hex)")),
        ("action_reward_type", (T, "Type of a block reward (block or uncle)")),
        ("action_type", (T, "Trace type: call, create, suicide or reward")),
        ("result_gas_used", (I, "Gas used by the call")), ("result_output", (T, "Returned data (hex)")),
        ("result_code", (T, "Code of the created contract (hex)")), ("result_address", (T, "Address of the created contract")),
        ("trace_address", (T, "Position of the call in the call tree")), ("subtraces", (I, "Number of child calls")),
        ("transaction_index", None), ("transaction_hash", None), ("block_number", None), ("block_hash", None),
        ("error", (T, "Error message when the call failed")), ("chain_id", None),
    ]),
    "logs": ("Event logs", [
        ("block_number", None), ("block_hash", None), ("transaction_index", None), ("log_index", None),
        ("transaction_hash", None), ("address", (T, "Address of the contract that emitted the log")),
        ("topic0", (T, "First topic: the event signature hash")), ("topic1", (T, "Second topic")),
        ("topic2", (T, "Third topic")), ("topic3", (T, "Fourth topic")), ("data", (T, "Non-indexed data (hex)")),
        ("n_data_bytes", (I, "Size of the data in bytes")), ("chain_id", None),
    ]),
    "native_transfers": ("Transfers of the native token (ETH, xDAI), extracted from traces. Files produced up to October 2026 also have transaction_index, transfer_index, value_binary and value_f64; files produced since November 2026 also have schema_version, event_sid, source_kind, source_index, event_type, trace_address and reward_type", [
        ("block_number", None), ("block_hash", None), ("transaction_hash", None),
        ("from_address", None), ("to_address", None), ("value_string", None), ("chain_id", None),
    ]),
    "erc20_transfers": ("ERC-20 Transfer events decoded from logs", [
        ("block_number", None), ("block_hash", None), ("transaction_index", None), ("log_index", None),
        ("transaction_hash", None), ("erc20", (T, "Address of the token contract")),
        ("from_address", None), ("to_address", None),
        ("value_binary", None), ("value_string", (T, "Amount in the token's base units, " + AMOUNT)), ("value_f64", None),
        ("chain_id", None),
    ]),
    "erc721_transfers": ("ERC-721 (NFT) Transfer events decoded from logs", [
        ("block_number", None), ("block_hash", None), ("transaction_index", None), ("log_index", None),
        ("transaction_hash", None), ("erc20", (T, "Address of the token contract")),
        ("from_address", None), ("to_address", None),
        ("token_id_binary", (T, "Token id as raw bytes (hex)")), ("token_id_string", (T, "Token id, " + AMOUNT)),
        ("token_id_f64", (F, "Token id as an approximate floating-point number")), ("chain_id", None),
    ]),
    "contracts": ("Contract creations", [
        ("block_number", None), ("block_hash", None), ("create_index", (I, "Position of the creation in its block")),
        ("transaction_hash", None), ("contract_address", (T, "Address of the created contract")),
        ("deployer", (T, "Sender of the transaction that created the contract")),
        ("factory", (T, "Address that executed the creation (a factory contract, or the deployer)")),
        ("init_code", (T, "Init code (hex)")), ("code", (T, "Runtime bytecode (hex)")),
        ("init_code_hash", (T, "Hash of the init code")), ("n_init_code_bytes", (I, "Size of the init code in bytes")),
        ("n_code_bytes", (I, "Size of the runtime bytecode in bytes")), ("code_hash", (T, "Hash of the runtime bytecode")),
        ("chain_id", None),
    ]),
}

UNI = {
    "block_sid": (I, "Block identifier"),
    "block_number": (I, "Block number (height)"),
    "timestamp": (I, "Block time, Unix time in seconds"),
    "block_hash": (T, "Block hash"),
    "parent_hash": (T, "Hash of the parent block"),
    "ledger_sid": (T, "Network identifier, see abstract_ledger (for example ethereum-mainnet)"),
    "schema_version": (I, "Schema version of the row (2)"),
    "tx_sid": (T, "Transaction identifier (empty for block rewards)"),
    "tx_hash": (T, "Transaction hash"),
    "tx_index": (I, "Position of the transaction in its block"),
    "tx_fees": (T, "Fee paid by the transaction in the smallest unit, " + AMOUNT),
    "tx_signer": (T, "Sender: the signing address (EVM) or an address of the spent inputs (Bitcoin)"),
    "transfer_sid": (T, "Identifier of the movement leg"),
    "transfer_index": (I, "Position of the movement in its transaction"),
    "amount": (T, "Amount in the smallest unit of the token, " + AMOUNT),
    "category": (T, "withdrawal (debit leg), deposit (credit leg), mint or burn"),
    "spender_address_sid": (T, "Account debited, see abstract_account"),
    "receiver_address_sid": (T, "Account credited, see abstract_account"),
    "token_sid": (T, "Token identifier, see abstract_token (the native coin is <ledger>_native)"),
    "event_sid": (T, "Identifier of the economic event (v2:<chain_id>:<block_hash>:...)"),
    "source_kind": (T, "Origin of the event: native (trace), log (token event), reward or fee"),
    "source_index": (T, "Position of the event in its source (trace path, log index or input/output index)"),
    "event_type": (T, "Type of the event (for example call, create, suicide, erc20, erc721, fee_payer)"),
}

EVM_V2 = {
    "abstract_block": ("Blocks (unified model)", ["block_sid", "block_number", "timestamp", "block_hash", "parent_hash", "ledger_sid", "schema_version",
        ("beneficiary_address_sid", (T, "Account that receives the priority fees and rewards")),
        ("base_fee_per_gas", (I, "Base fee per gas in wei (empty before the London upgrade)"))]),
    "abstract_transaction": ("Transactions (unified model)", ["tx_sid", "tx_hash", "block_sid", "tx_index", "tx_fees", "tx_signer", "ledger_sid", "schema_version",
        ("success", (B, "Whether the transaction succeeded (failed transactions still pay their fees)"))]),
    "abstract_token_transfer": ("Movements of the native coin and of tokens, including block rewards, as debit and credit legs; fee payments are in abstract_fee_movement", [
        "transfer_sid", "transfer_index", "amount", "category", "tx_sid", "spender_address_sid", "receiver_address_sid", "token_sid",
        "schema_version", "event_sid", "block_sid", "block_hash", "source_kind", "source_index", "event_type"]),
    "abstract_event": ("Economic events: one row per transfer, reward or fee before the split into legs", [
        "event_sid", "schema_version", "block_sid", "block_hash", "tx_sid", "event_type", "source_kind", "source_index",
        ("reward_type", (T, "Type of a block reward (block or uncle)")),
        ("from_address_sid", (T, "Account debited")), ("to_address_sid", (T, "Account credited")), "amount", "token_sid"]),
    "abstract_fee": ("Fee split of each transaction: execution fee, base fee burn, tip to the beneficiary, blob fee burn", [
        ("fee_sid", (T, "Fee identifier")), "tx_sid", "block_sid", "schema_version",
        ("payer_address_sid", (T, "Account that pays the fee")),
        ("beneficiary_address_sid", (T, "Account that receives the tip")), "token_sid",
        ("execution_fee", (T, "Gas fee in wei, " + AMOUNT)), ("base_burn", (T, "Burnt base fee in wei, " + AMOUNT)),
        ("beneficiary_tip", (T, "Tip paid to the beneficiary in wei, " + AMOUNT)), ("blob_burn", (T, "Burnt blob fee in wei, " + AMOUNT)),
        ("total_fee", (T, "Total fee in wei, " + AMOUNT)), ("fee_rule", (T, "Fee rule applied (for example evm-execution-v2)"))]),
    "abstract_fee_movement": ("Fee payments as debit and credit legs (same columns as abstract_token_transfer)", [
        "transfer_sid", "transfer_index", "amount", "category", "tx_sid", "spender_address_sid", "receiver_address_sid", "token_sid",
        "schema_version", "event_sid", "block_sid", "block_hash", "source_kind", "source_index", "event_type"]),
}

BTC_V2 = {
    "abstract_block": ("Blocks (unified model)", ["block_sid", "block_number", "timestamp", "block_hash", "parent_hash", "ledger_sid"]),
    "abstract_transaction": ("Transactions (unified model)", ["tx_sid", "tx_hash", "block_sid", "tx_index", "tx_fees", "tx_signer", "ledger_sid", "schema_version",
        ("legacy_tx_sid", (T, "Version 1 identifier, kept for compatibility; not a unique key"))]),
    "abstract_token_transfer": ("Movements of bitcoin: spent inputs (debit legs) and created outputs (credit legs)", [
        "transfer_sid", "transfer_index", "amount", "category", "tx_sid", "spender_address_sid", "receiver_address_sid", "token_sid",
        "schema_version", ("legacy_transfer_sid", (T, "Version 1 identifier, kept for compatibility; not a unique key")),
        "event_sid", "block_sid", "block_hash",
        ("spender_kind", (T, "Kind of the debited account identity (address or script)")),
        ("receiver_kind", (T, "Kind of the credited account identity (address or script)")),
        ("prevout_tx_hash", (T, "Hash of the transaction that created the spent output")),
        ("prevout_index", (I, "Index of the spent output")),
        ("script_pub_key_hex", (T, "Locking script of the output (hex)")),
        ("provably_unspendable", (B, "True for OP_RETURN outputs and the genesis output"))]),
    "abstract_account_identity": ("Account identities: validated addresses, or script:<sha256 of the locking script> for outputs without a standard address", [
        ("account_sid", (T, "Account identifier")), ("identity_kind", (T, "address or script")),
        ("canonical_address", (T, "Validated address")), ("script_hash", (T, "Hash of the locking script")),
        ("script_pub_key_hex", (T, "Locking script (hex)")), ("script_type", (T, "Script type (for example pubkeyhash, witness_v1_taproot)")),
        ("legacy_script_alias", (T, "Version 1 alias of the script")), "schema_version", "ledger_sid"]),
}

REGISTRIES = {
    "abstract_ledger": ("abstract_ledger.csv.xz", "One row per network", [
        "ledger_sid", ("protocol_name", (T, "Protocol name")), ("chain_id", (I, "Chain id")),
        ("network_name", (T, "Network name")), ("is_mainnet", (B, "Whether the network is a mainnet")),
        ("model_type", (T, "account-based or utxo"))]),
    "abstract_account": ("{net}__abstract_account.csv", "Accounts seen on the network", [
        ("account_sid", (T, "Account identifier")), ("address", (T, "Address")), ("type", (T, "Account type (unknown when not determined)")),
        ("create_time", (I, "First appearance, Unix time in seconds")), ("last_active", (I, "Last activity, Unix time in seconds")),
        ("creator_address", (T, "Creator of a contract account")), ("label", (T, "Label")), "ledger_sid"]),
    "abstract_token": ("{net}__abstract_token.csv.xz", "Tokens seen on the network, including the native coin", [
        "token_sid", ("token_address", (T, "Address of the token contract")), ("token_id", (T, "Token id (ERC-721)")),
        ("token_symbol", (T, "Symbol")), ("token_standard", (T, "Token standard (erc20, erc721, or native for the native coin)")),
        ("token_decimals", (I, "Number of decimals")), "ledger_sid"]),
}

BTC_RAW = {
    "blocks": ("Block headers", [
        ("hash", T, "Block hash"), ("size", I, "Size in bytes"), ("stripped_size", I, "Size without witness data in bytes"),
        ("weight", I, "Block weight"), ("number", I, "Block height"), ("version", I, "Block version"),
        ("merkle_root", T, "Merkle root of the transactions"), ("timestamp", I, "Block time, Unix time in seconds"),
        ("nonce", T, "Nonce (hex)"), ("bits", T, "Difficulty target in compact form (hex)"),
        ("coinbase_param", T, "Coinbase input data (hex)"), ("transaction_count", I, "Number of transactions")]),
    "transactions": ("Transactions as returned by the node: the value, type and addresses of each spent input are empty", None),
    "enriched_transactions": ("Transactions with the value, type and addresses of each spent input filled from the output it spends", None),
    "witness": ("Segregated witness items, one row per item", [
        ("block_hash", T, "Block hash"), ("height", I, "Block height"), ("block_time", I, "Block time, Unix time in seconds"),
        ("block_time_iso", D, "Block time, ISO 8601"), ("txid", T, "Transaction id"), ("vin", I, "Input index"),
        ("witness_index", I, "Position of the item in the witness stack"), ("witness_item_hex", T, "Witness item (hex)")]),
}

BTC_TX = [
    ("hash", T, "Transaction id"), ("size", I, "Size in bytes"), ("virtual_size", I, "Virtual size in vbytes"),
    ("version", I, "Transaction version"), ("lock_time", I, "Lock time"), ("block_number", I, "Block height"),
    ("block_hash", T, "Block hash"), ("block_timestamp", I, "Block time, Unix time in seconds"),
    ("is_coinbase", B, "Whether this is the coinbase transaction"), ("index", I, "Position in the block"),
    ("input_count", I, "Number of inputs"), ("output_count", I, "Number of outputs"),
    ("input_value", I, "Total value of the inputs in satoshi"), ("output_value", I, "Total value of the outputs in satoshi"),
    ("fee", I, "Fee in satoshi (inputs minus outputs)"),
]
BTC_INPUT = [
    ("index", I, "Input index"), ("spent_transaction_hash", T, "Transaction that created the spent output"),
    ("spent_output_index", I, "Index of the spent output"), ("script_asm", T, "Unlocking script (assembly)"),
    ("script_hex", T, "Unlocking script (hex)"), ("sequence", I, "Sequence number"),
    ("type", T, "Type of the spent output"), ("value", I, "Value of the spent output in satoshi"),
]
BTC_OUTPUT = [
    ("index", I, "Output index"), ("script_asm", T, "Locking script (assembly)"), ("script_hex", T, "Locking script (hex)"),
    ("type", T, "Output type (for example pubkeyhash, witness_v1_taproot, nulldata)"), ("value", I, "Value in satoshi"),
]

UTXO = {
    "utxo_inputs": ("Spent outputs, partitioned by the first two hexadecimal characters of the output transaction hash", [
        ("output_tx_hash", T, "Transaction that created the output"), ("output_index", I, "Output index"),
        ("spending_tx_hash", T, "Transaction that spent the output"), ("spent_block", I, "Height of the spending block"),
        ("spent_time", I, "Time of the spending block, Unix time in seconds")]),
    "utxo_outputs": ("Created outputs, partitioned by the first two hexadecimal characters of the transaction hash", [
        ("output_tx_hash", T, "Transaction that created the output"), ("output_index", I, "Output index"),
        ("address", T, "Address of the output"), ("value", I, "Value in satoshi"),
        ("created_block", I, "Height of the creating block"), ("created_time", I, "Time of the creating block, Unix time in seconds")]),
}

NETWORKS = {
    "ethereum": {
        "name": "Ethereum On-Chain Data", "start": "2015-07-30", "end": "..", "dateModified": "2026-12-09",
        "description": "Complete Ethereum blockchain data since the first block (30 July 2015), extracted from our own nodes and updated daily: raw blocks, transactions, traces, logs, native, ERC-20 and ERC-721 transfers and contract creations, plus unified tables following the FairOnChain unified data model.",
        "keywords": ["Ethereum", "ETH", "blockchain", "smart contracts", "EVM", "on-chain data"], "unified": "evm",
    },
    "gnosis": {
        "name": "Gnosis On-Chain Data", "start": "2018-10-08", "end": "..", "dateModified": "2026-12-09",
        "description": "Complete Gnosis Chain data since block 1 (8 October 2018, when the chain launched as xDai Chain), extracted from our own node and updated daily: the same raw tables as Ethereum, plus unified tables following the FairOnChain unified data model.",
        "keywords": ["Gnosis", "xDai", "GNO", "blockchain", "EVM", "on-chain data"], "unified": "evm",
    },
    "hoodi": {
        "name": "Hoodi Testnet Data", "start": "2025-03-17", "end": "..", "dateModified": "2026-12-09",
        "description": "Complete data of Hoodi, the Ethereum testnet for validators and staking that replaced Holesky, since its launch on 17 March 2025, extracted from our own node and updated daily: the same raw tables as Ethereum, plus unified tables following the FairOnChain unified data model.",
        "keywords": ["Hoodi", "Ethereum", "testnet", "blockchain", "EVM", "on-chain data"], "unified": "evm",
    },
    "holesky": {
        "name": "Holesky Testnet Data", "start": "2023-09-28", "end": "2025-03-09", "dateModified": "2025-03-09", "live": False,
        "description": "Archive of Holesky, the Ethereum testnet retired in 2025 and replaced by Hoodi: raw data from 28 September 2023 to 9 March 2025 (block 3,420,289), with the same raw tables as Ethereum. No unified data and no further updates.",
        "keywords": ["Holesky", "Ethereum", "testnet", "blockchain", "EVM", "on-chain data"], "unified": None,
    },
    "bitcoin": {
        "name": "Bitcoin On-Chain Data", "start": "2009-01-03", "end": "..", "dateModified": "2026-12-09",
        "description": "Complete Bitcoin blockchain data since the genesis block (3 January 2009), extracted from our own node and updated daily: raw blocks, transactions with their inputs and outputs, and witness data, plus unified tables following the FairOnChain unified data model.",
        "keywords": ["Bitcoin", "BTC", "blockchain", "UTXO", "on-chain data"], "unified": "btc",
    },
}

LAYOUT = (
    " Files are in one folder per day ({net}/raw/<year>/<month>/<day>/ and {net}/unified/<year>/<month>/<day>/) on "
    + FILES.rsplit("/", 1)[0] + "/ and are compressed with xz. The file server is open (no account); scripts first get an "
    "anonymous token with POST /api/login, then send it in the X-Auth header: /api/resources/<path>/ lists a folder and "
    "/api/raw/<path> downloads a file. Paths in this file are relative to " + FILES + "/{net}/. Tables and rules: "
    + SITE + "/schema"
)


def field(rs, name, dtype, desc, source):
    if "fileSet" in source:
        source = dict(source, fileSet={"@id": source["fileSet"]["@id"] + "-files"})
    return {"@type": "cr:Field", "@id": f"{rs}/{name}", "name": name, "description": desc, "dataType": dtype, "source": source}


def csv_record_set(rs, desc, fileset, columns, shared):
    fields = []
    for col in columns:
        if isinstance(col, str):
            name, spec = col, None
        else:
            name, spec = col
        dtype, d = spec or shared[name]
        fields.append(field(rs, name, dtype, d, {"fileSet": {"@id": fileset}, "extract": {"column": name}}))
    return {"@type": "cr:RecordSet", "@id": rs, "name": rs, "description": desc, "field": fields}


def json_fields(rs, fileset, cols, prefix="$."):
    return [field(rs, n, t, d, {"fileSet": {"@id": fileset}, "extract": {"jsonPath": prefix + n}}) for n, t, d in cols]


def file_set(rs, includes, fmt, desc):
    # The file set of record set "x" has the id "x-files" (ids must be unique).
    return {"@type": "cr:FileSet", "@id": rs + "-files", "name": rs + "-files", "description": desc, "encodingFormat": fmt, "includes": includes}


def base(meta, url, net=None):
    doc = {
        "@context": CONTEXT,
        "@type": "sc:Dataset",
        "conformsTo": "http://mlcommons.org/croissant/1.1",
        "name": meta["name"],
        "description": meta["description"],
        "url": url,
        "sameAs": f"{FILES}/{net}/" if net else url,
        "license": LICENSE,
        "isAccessibleForFree": True,
        "creator": ORG,
        "publisher": ORG,
        "citeAs": CITE_AS,
        "keywords": meta["keywords"],
        "inLanguage": "en",
        "temporalCoverage": f"{meta['start']}/{meta['end']}",
        "dateModified": meta["dateModified"],
        "isLiveDataset": meta.get("live", True),
        "distribution": [],
        "recordSet": [],
    }
    if not doc["isLiveDataset"]:
        del doc["isLiveDataset"]
    return doc


def evm(net, meta):
    doc = base(meta, f"{SITE}/datasets", net)
    layout = LAYOUT.format(net=net)
    if meta["unified"] is None:
        layout = layout.replace(f" and {net}/unified/<year>/<month>/<day>/", "")
    doc["description"] += layout
    for table, (desc, cols) in EVM_RAW.items():
        fs = f"raw-{table}"
        doc["distribution"].append(file_set(fs, f"raw/*/*/*/{net}__{table}__*.csv.xz", "text/csv",
                                            f"Raw {table} files (CSV compressed with xz), one per day"))
        doc["recordSet"].append(csv_record_set(fs, f"Raw data: {desc}", fs, cols, EVM))
    if meta["unified"] == "evm":
        add_unified(doc, net, EVM_V2, "Unified data, schema version 2: ")
    return doc


def add_unified(doc, net, tables, label):
    for table, (desc, cols) in tables.items():
        fs = f"unified-{table}"
        doc["distribution"].append(file_set(fs, f"unified/*/*/*/{net}__{table}__*.csv.xz", "text/csv",
                                            f"Unified {table} files (CSV compressed with xz), one per day. Use only day folders "
                                            "that contain a completion receipt (schema version 2); older folders use version 1, "
                                            "with fewer columns and tables"))
        doc["recordSet"].append(csv_record_set(fs, label + desc, fs, cols, UNI))
    for reg, (path, desc, cols) in REGISTRIES.items():
        fs = f"registry-{reg}"
        doc["distribution"].append(file_set(fs, "unified/" + path.format(net=net), "text/csv", f"Registry: {desc}"))
        doc["recordSet"].append(csv_record_set(fs, f"Registry: {desc}", fs, cols, UNI))


def bitcoin(meta):
    net = "bitcoin"
    doc = base(meta, f"{SITE}/datasets", net)
    doc["description"] += LAYOUT.format(net=net).replace("compressed with xz", "compressed with xz (raw files are JSON Lines)")
    for table, (desc, cols) in BTC_RAW.items():
        fs = f"raw-{table}"
        doc["distribution"].append(file_set(fs, f"raw/*/*/*/{table}_*.json.xz", "application/jsonlines",
                                            f"Raw {table} files (JSON Lines compressed with xz), one per day"))
        if cols is not None:
            fields = json_fields(fs, fs, cols)
        else:
            fields = json_fields(fs, fs, BTC_TX)
            for nested, sub in (("inputs", BTC_INPUT), ("outputs", BTC_OUTPUT)):
                f = field(fs, nested, None, f"Transaction {nested}", {"fileSet": {"@id": fs}, "extract": {"jsonPath": f"$.{nested}"}})
                del f["dataType"]
                f["isArray"] = True
                f["arrayShape"] = "-1"
                f["subField"] = [field(f"{fs}/{nested}", n, t, d, {"fileSet": {"@id": fs}, "extract": {"jsonPath": n}}) for n, t, d in sub]
                fields.append(f)
        doc["recordSet"].append({"@type": "cr:RecordSet", "@id": fs, "name": fs, "description": f"Raw data: {desc}", "field": fields})
    add_unified(doc, net, BTC_V2, "Unified data, schema version 2: ")
    for table, (desc, cols) in UTXO.items():
        fs = table
        doc["distribution"].append(file_set(fs, f"unified/{table}/tx_prefix=*/*.parquet", "application/x-parquet",
                                            f"Parquet files of {desc.lower()}, one file per day and prefix, from 2009 to 2024"))
        doc["recordSet"].append({"@type": "cr:RecordSet", "@id": fs, "name": fs, "description": desc,
                                 "field": [field(fs, n, t, d, {"fileSet": {"@id": fs}, "extract": {"column": n}}) for n, t, d in cols]})
    return doc


PRICE = {
    "timestamp": (D, "Block time of the swap (UTC)"),
    "block_number": (I, "Block number"), "transaction_hash": (T, "Transaction hash"), "log_index": (I, "Position of the log in its block"),
    "pool_address": (T, "Address of the pool"), "pool_fee_tier": (I, "Pool fee tier in hundredths of a basis point (3000 = 0.3 %)"),
    "chain_id": (I, "Chain id (1)"), "sqrt_price_x96": (T, "Pool price after the swap, as sqrt(price) * 2^96 (v3 pools), " + AMOUNT),
    "liquidity": (T, "Pool liquidity after the swap (v3 pools), " + AMOUNT), "tick": (I, "Pool tick after the swap (v3 pools)"),
    "extraction_run_id": (T, "Identifier of the extraction run"), "schema_version": (T, "Version of the file format"),
    "extraction_timestamp_utc": (D, "Start time of the extraction run (UTC), identical for all rows of a run; not the time the event was first observed"), "client_name": (T, "Ethereum client used for the extraction"),
    "client_version": (T, "Version of the client"), "node_chain_id": (I, "Chain id reported by the node"),
    "node_head_block_at_extraction": (I, "Head block of the node at extraction time"),
    "node_sync_completion_block": (I, "Block up to which the node was synchronised"),
    "rpc_method_used": (T, "JSON-RPC methods used"), "extraction_script_hash": (T, "Hash of the extraction script"),
    "abi_hash": (T, "Hash of the contract ABI used for decoding"), "network_name": (T, "Network name (ethereum_mainnet)"),
    "block_timestamp_utc": (D, "Block time (UTC)"), "block_hash": (T, "Block hash"), "transaction_index": (I, "Position of the transaction in its block"),
    "event_signature": (T, "Hash of the Swap event signature"), "dex_protocol": (T, "Exchange protocol (uniswap, sushiswap, curve)"),
    "dex_version": (T, "Protocol version"), "token0_address": (T, "Address of token0 of the pool"), "token1_address": (T, "Address of token1 of the pool"),
    "token0_symbol": (T, "Symbol of token0"), "token1_symbol": (T, "Symbol of token1"),
    "token0_decimals": (I, "Decimals of token0"), "token1_decimals": (I, "Decimals of token1"),
    "amount0_raw": (T, "Change of the pool balance of token0 in base units, " + AMOUNT), "amount1_raw": (T, "Change of the pool balance of token1 in base units, " + AMOUNT),
    "amount0_normalized": (F, "Change of the pool balance of token0, in token units"), "amount1_normalized": (F, "Change of the pool balance of token1, in token units"),
    "swap_sender": (T, "Sender of the swap"), "swap_recipient": (T, "Recipient of the swap"), "swap_direction": (T, "Direction of the swap (token0_to_token1 or token1_to_token0)"),
    "base_token_address": (T, "Address of the priced token"), "quote_token_address": (T, "Address of the token the price is expressed in"),
    "base_token_symbol": (T, "Symbol of the priced token"), "quote_token_symbol": (T, "Symbol of the token the price is expressed in"),
    "price_source_field": (T, "How the price was computed (for example amount_ratio)"),
    "pool_tvl_threshold_used": (F, "Liquidity threshold used for the quality flags"), "reserve0": (T, "Pool reserve of token0 at the block (v2 pools)"),
    "reserve1": (T, "Pool reserve of token1 at the block (v2 pools)"), "pool_tvl_at_block": (F, "Value locked in the pool at the block"),
    "slip_1k": (F, "Estimated price impact of a trade of 1,000 units of the quote token"), "slip_10k": (F, "Estimated price impact of a trade of 10,000 units of the quote token"),
    "quality_flags": (T, "ok, or quality warnings separated by | (for example low_liquidity|extreme_slippage)"),
    # Chainlink
    "global_round_id": (T, "Chainlink round id (phase and aggregator round), " + AMOUNT), "phase": (I, "Phase of the feed"),
    "aggregator_round": (I, "Round of the aggregator in this phase"), "round_updated_at_utc": (D, "Time of the price update (UTC)"),
    "answer_normalized": (F, "Price in USD"), "answer_raw": (T, "Price as returned by the feed, before applying the decimals, " + AMOUNT),
    "answered_in_round": (T, "Round in which the answer was computed, " + AMOUNT), "round_started_at_utc": (D, "Start of the round (UTC)"),
    "answer_status": (T, "Status of the answer (ok when valid)"), "feed_proxy_address": (T, "Address of the feed proxy contract"),
    "aggregator_address": (T, "Address of the aggregator contract"), "feed_description": (T, "Feed description (for example ETH / USD)"),
    "base_asset": (T, "Priced asset"), "quote_asset": (T, "Currency of the price"), "feed_decimals": (I, "Decimals of the feed"),
    "chainlink_version": (I, "Version of the feed contract"), "heartbeat_seconds": (I, "Maximum time between two updates in seconds"),
    "deviation_threshold_bps": (I, "Price change that triggers an update, in basis points"),
}


def price_column(name, header):
    if name in PRICE:
        return PRICE[name]
    if name.startswith("price_"):
        quote, base_ = name[len("price_"):].split("_per_")
        return F, f"Price of one {base_.upper()} in {quote.upper()}"
    if name.startswith("volume_"):
        return F, f"Volume of the swap in {name[len('volume_'):].upper()}"
    if name.endswith("_amount"):
        return F, f"Change of the pool balance of {name[:-len('_amount')].upper()}, in token units"
    raise KeyError(name)


def prices():
    meta = {
        "name": "Open Prices", "start": "2019-12-12", "end": "..", "dateModified": "2026-12-09",
        "description": "Crypto-asset prices covering December 2019 to today, read from Ethereum mainnet through our own archive node: Chainlink oracle rounds (ETH, LINK, UNI, AAVE, COMP, USDC and USDT in USD) and the swaps of selected Uniswap v2 and v3, SushiSwap v2 and v3 and Curve pools, with the provenance of each row. Historical data were extracted retrospectively; new data are added daily. Plain CSV files with UTC timestamps, in "
        + FILES + "/ethereum/prices/ (same download method as the blockchain datasets, see " + SITE + "/datasets). Documentation: https://fair.deepmining.ch/",
        "keywords": ["prices", "crypto-asset prices", "Chainlink", "Uniswap", "SushiSwap", "Curve", "DEX", "Ethereum", "DeFi"],
    }
    doc = base(meta, "https://fair.deepmining.ch/", "ethereum/prices")
    headers = json.loads((ROOT / "_croissant" / "price_columns.json").read_text())
    chainlink = sorted(n for n in headers if n.startswith("chainlink_"))
    first = headers[chainlink[0]]
    assert all(headers[n] == first for n in chainlink), "Chainlink files no longer share the same columns"
    doc["distribution"].append(file_set("chainlink", "chainlink_*_usd.csv", "text/csv",
                                        "Chainlink price feeds, one file per feed: " + ", ".join(chainlink)))
    doc["recordSet"].append({"@type": "cr:RecordSet", "@id": "chainlink", "name": "chainlink",
                             "description": "Chainlink oracle rounds, one row per round",
                             "field": [field("chainlink", c, *PRICE[c], {"fileSet": {"@id": "chainlink"}, "extract": {"column": c}}) for c in first]})
    for name in sorted(n for n in headers if not n.startswith("chainlink_")):
        rs = name[:-len(".csv")]
        doc["distribution"].append(file_set(rs, name, "text/csv", f"Swaps of the pool {rs}"))
        doc["recordSet"].append({"@type": "cr:RecordSet", "@id": rs, "name": rs, "description": f"Swaps of the pool {rs}, one row per swap",
                                 "field": [field(rs, c, *price_column(c, headers[name]), {"fileSet": {"@id": rs}, "extract": {"column": c}})
                                           for c in headers[name]]})
    return doc


def write(name, doc):
    OUT.mkdir(exist_ok=True)
    path = OUT / f"{name}.json"
    if path.exists():
        # Keep the date set by the daily cron job.
        doc["dateModified"] = json.loads(path.read_text()).get("dateModified", doc["dateModified"])
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")


def main():
    for net, meta in NETWORKS.items():
        write(net, bitcoin(meta) if net == "bitcoin" else evm(net, meta))
    write("prices", prices())


if __name__ == "__main__":
    main()
