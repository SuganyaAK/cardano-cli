# cardano-cli help consistency report

621 help files read.

| Check | Findings |
|---|---|
| Help text that names another role than its flag (`role-mismatch`) | 3 |
| Options or commands with no help text (`missing-description`) | 0 |
| Flags with no help text (in the usage line, missing from the option list) (`undocumented-option`) | 12 |
| Flags in the option list that are missing from the usage line (`unused-option`) | 3 |
| One flag with several argument names (`metavar-drift`) | 4 |
| Same command and flag, worded differently per era (`description-drift`) | 0 |
| Flags present in one era only (`era-option-diff`) | 86 |
| Commands present in one era only (`era-command-diff`) | 8 |
| Flags that differ only in separators or a plural s (`flag-spelling`) | 3 |
| Command descriptions without a final full stop (`command-description-style`) | 248 |
| Different flags with the same metavar and help text (`shared-description`) | 31 |

## Help text that names another role than its flag

| Where | Finding |
|---|---|
| `--all-spos` | says DRep: "Query for all DReps." (x3) |
| `--cc-hot-script-hash` | says cold: "Cold Native or Plutus script file hash (hex-encoded). Obtain it with "cardano-cli hash script ..."." (x4) |
| `--drep-script-hash` | says cold: "Cold Native or Plutus script file hash (hex-encoded). Obtain it with "cardano-cli hash script ..."." (x4) |

## Flags with no help text (in the usage line, missing from the option list)

| Where | Finding |
|---|---|
| `compatible conway governance vote create` | --abstain |
| `compatible conway governance vote create` | --no |
| `compatible conway governance vote create` | --yes |
| `conway governance vote create` | --abstain |
| `conway governance vote create` | --no |
| `conway governance vote create` | --yes |
| `dijkstra governance vote create` | --abstain |
| `dijkstra governance vote create` | --no |
| `dijkstra governance vote create` | --yes |
| `latest governance vote create` | --abstain |
| `latest governance vote create` | --no |
| `latest governance vote create` | --yes |

## Flags in the option list that are missing from the usage line

| Where | Finding |
|---|---|
| `conway stake-pool id` | --output-format (its help text says deprecated) |
| `dijkstra stake-pool id` | --output-format (its help text says deprecated) |
| `latest stake-pool id` | --output-format (its help text says deprecated) |

## One flag with several argument names

| Where | Finding |
|---|---|
| `--address` | ADDRESS x12, STRING x12 |
| `--max-tx-size` | WORD32 x9, NATURAL x2 |
| `--security-param` | NON_ZERO_WORD64 x3, INT x1 |
| `--start-time` | UTC_TIME x15, POSIXSECONDS x2 |

## Flags present in one era only

| Where | Finding |
|---|---|
| `governance action create-protocol-parameters-update` | --leios-announcement-period-length only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --leios-committee-size only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --leios-diffusion-period-length only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --leios-quorum-stake-threshold only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --leios-vote-period-length only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-endorser-block-execution-units only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-endorser-block-references-size only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-endorser-block-txs-size only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-pledge-leverage only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-ref-script-size-per-block only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-ref-script-size-per-endorser-block only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --max-ref-script-size-per-tx only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --min-pool-margin only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --no-max-pledge-leverage only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --no-peras-bootstrap-round only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --peras-bootstrap-round only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --peras-cert-boost only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --peras-healing-factor only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --peras-min-candidate-block-age only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --peras-quorum-threshold-safety-margin only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --peras-target-committee-size only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --ref-inputs-cost-per-datum-byte only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --ref-inputs-cost-per-multi-asset-policy only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --ref-script-cost-multiplier only in dijkstra (conway / dijkstra) |
| `governance action create-protocol-parameters-update` | --ref-script-cost-stride only in dijkstra (conway / dijkstra) |
| `stake-pool registration-certificate` | --bls-signing-key-file only in dijkstra (conway / dijkstra) |
| `transaction build` | --account-balance-interval only in dijkstra (conway / dijkstra) |
| `transaction build` | --certificate-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build` | --direct-deposit only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-redeemer-cbor-file only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-redeemer-file only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-redeemer-value only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-script-file only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-script-hash only in dijkstra (conway / dijkstra) |
| `transaction build` | --guard-tx-in-reference only in dijkstra (conway / dijkstra) |
| `transaction build` | --mint-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build` | --proposal-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build` | --script-invalid only in conway (conway / dijkstra) |
| `transaction build` | --script-valid only in conway (conway / dijkstra) |
| `transaction build` | --simple-guard-script-tx-in-reference only in dijkstra (conway / dijkstra) |
| `transaction build` | --spending-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build` | --starting-account-balance-interval only in dijkstra (conway / dijkstra) |
| `transaction build` | --vote-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build` | --withdrawal-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --account-balance-interval only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --certificate-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --direct-deposit only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-execution-units only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-redeemer-cbor-file only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-redeemer-file only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-redeemer-value only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-script-file only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-script-hash only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --guard-tx-in-reference only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --mint-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --proposal-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --script-invalid only in conway (conway / dijkstra) |
| `transaction build-estimate` | --script-valid only in conway (conway / dijkstra) |
| `transaction build-estimate` | --simple-guard-script-tx-in-reference only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --spending-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --starting-account-balance-interval only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --vote-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-estimate` | --withdrawal-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --account-balance-interval only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --certificate-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --direct-deposit only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-execution-units only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-redeemer-cbor-file only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-redeemer-file only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-redeemer-value only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-script-file only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-script-hash only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --guard-tx-in-reference only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --mint-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --proposal-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --script-invalid only in conway (conway / dijkstra) |
| `transaction build-raw` | --script-valid only in conway (conway / dijkstra) |
| `transaction build-raw` | --signed-sub-tx-file only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --simple-guard-script-tx-in-reference only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --spending-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --starting-account-balance-interval only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --vote-plutus-script-v4 only in dijkstra (conway / dijkstra) |
| `transaction build-raw` | --withdrawal-plutus-script-v4 only in dijkstra (conway / dijkstra) |

## Commands present in one era only

| Where | Finding |
|---|---|
| `node key-gen-BLS` | only in dijkstra (conway / dijkstra) |
| `stake-pool bls-registration-certificate offline` | only in dijkstra (conway / dijkstra) |
| `sub-transaction` | only in dijkstra (conway / dijkstra) |
| `sub-transaction assemble` | only in dijkstra (conway / dijkstra) |
| `sub-transaction build-raw` | only in dijkstra (conway / dijkstra) |
| `sub-transaction sign` | only in dijkstra (conway / dijkstra) |
| `sub-transaction txid` | only in dijkstra (conway / dijkstra) |
| `sub-transaction witness` | only in dijkstra (conway / dijkstra) |

## Flags that differ only in separators or a plural s

| Where | Finding |
|---|---|
| `--drep-key` | --drep-key x8, --drep-keys x3 |
| `--tx-in` | --tx-in x23, --txin x2 |
| `--tx-out` | --tx-out x22, --txout x4 |

## Command descriptions without a final full stop

| Where | Finding |
|---|---|
| `byron` | "Byron specific commands" |
| `byron genesis` | "Byron genesis block commands" |
| `byron governance` | "Byron governance commands" |
| `byron key` | "Byron key utility commands" |
| `byron miscellaneous` | "Byron miscellaneous commands" |
| `byron transaction` | "Byron transaction commands" |
| `cip-format cip-129` | "ps://github.com/cardano-foundation/CIPs/tree/master/CIP-0129" |
| `cip-format cip-129 committee-cold-key` | "Convert committee cold key to the cip-129 compliant format" |
| `cip-format cip-129 committee-hot-key` | "Convert committee hot key to the cip-129 compliant format" |
| `cip-format cip-129 drep` | "onvert drep verification key to the cip-129 compliant format" |
| `cip-format cip-129 governance-action-id` | "Convert governance action id to the cip-129 compliant format" |
| `compatible allegra` | "Allegra era commands" |
| `compatible allegra governance create-genesis-key-delegation-certificate` | "Create a genesis key delegation certificate" |
| `compatible allegra governance create-mir-certificate` | "Create an MIR (Move Instantaneous Rewards) certificate" |
| `compatible allegra governance create-mir-certificate stake-addresses` | "Create an MIR certificate to pay stake addresses" |
| `compatible allegra governance create-mir-certificate transfer-to-rewards` | "ficate to transfer from the treasury pot to the reserves pot" |
| `compatible allegra governance create-mir-certificate transfer-to-treasury` | "ficate to transfer from the reserves pot to the treasury pot" |
| `compatible allegra stake-address registration-certificate` | "Create a stake address registration certificate" |
| `compatible allegra stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `compatible alonzo` | "Alonzo era commands" |
| `compatible alonzo governance create-genesis-key-delegation-certificate` | "Create a genesis key delegation certificate" |
| `compatible alonzo governance create-mir-certificate` | "Create an MIR (Move Instantaneous Rewards) certificate" |
| `compatible alonzo governance create-mir-certificate stake-addresses` | "Create an MIR certificate to pay stake addresses" |
| `compatible alonzo governance create-mir-certificate transfer-to-rewards` | "ficate to transfer from the treasury pot to the reserves pot" |
| `compatible alonzo governance create-mir-certificate transfer-to-treasury` | "ficate to transfer from the reserves pot to the treasury pot" |
| `compatible alonzo stake-address registration-certificate` | "Create a stake address registration certificate" |
| `compatible alonzo stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `compatible babbage` | "Babbage era commands" |
| `compatible babbage governance create-genesis-key-delegation-certificate` | "Create a genesis key delegation certificate" |
| `compatible babbage governance create-mir-certificate` | "Create an MIR (Move Instantaneous Rewards) certificate" |
| `compatible babbage governance create-mir-certificate stake-addresses` | "Create an MIR certificate to pay stake addresses" |
| `compatible babbage governance create-mir-certificate transfer-to-rewards` | "ficate to transfer from the treasury pot to the reserves pot" |
| `compatible babbage governance create-mir-certificate transfer-to-treasury` | "ficate to transfer from the reserves pot to the treasury pot" |
| `compatible babbage stake-address registration-certificate` | "Create a stake address registration certificate" |
| `compatible babbage stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `compatible conway` | "Conway era commands" |
| `compatible conway governance committee create-cold-key-resignation-certificate` | "esignation certificate for a Constitutional Committee Member" |
| `compatible conway governance committee create-hot-key-authorization-certificate` | "horization certificate for a Constitutional Committee Member" |
| `compatible conway governance committee key-gen-cold` | "Create a cold key pair for a Constitutional Committee Member" |
| `compatible conway governance committee key-gen-hot` | "Create a hot key pair for a Constitutional Committee Member" |
| `compatible conway governance committee key-hash` | "Print the identifier (hash) of a public key" |
| `compatible conway stake-address registration-certificate` | "Create a stake address registration certificate" |
| `compatible conway stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `compatible mary` | "Mary era commands" |
| `compatible mary governance create-genesis-key-delegation-certificate` | "Create a genesis key delegation certificate" |
| `compatible mary governance create-mir-certificate` | "Create an MIR (Move Instantaneous Rewards) certificate" |
| `compatible mary governance create-mir-certificate stake-addresses` | "Create an MIR certificate to pay stake addresses" |
| `compatible mary governance create-mir-certificate transfer-to-rewards` | "ficate to transfer from the treasury pot to the reserves pot" |
| `compatible mary governance create-mir-certificate transfer-to-treasury` | "ficate to transfer from the reserves pot to the treasury pot" |
| `compatible mary stake-address registration-certificate` | "Create a stake address registration certificate" |
| `compatible mary stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `compatible shelley` | "Shelley era commands" |
| `compatible shelley governance create-genesis-key-delegation-certificate` | "Create a genesis key delegation certificate" |
| `compatible shelley governance create-mir-certificate` | "Create an MIR (Move Instantaneous Rewards) certificate" |
| `compatible shelley governance create-mir-certificate stake-addresses` | "Create an MIR certificate to pay stake addresses" |
| `compatible shelley governance create-mir-certificate transfer-to-rewards` | "ficate to transfer from the treasury pot to the reserves pot" |
| `compatible shelley governance create-mir-certificate transfer-to-treasury` | "ficate to transfer from the reserves pot to the treasury pot" |
| `compatible shelley stake-address registration-certificate` | "Create a stake address registration certificate" |
| `compatible shelley stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `conway` | "Conway era commands" |
| `conway genesis get-ver-key` | "Derive the verification key from a signing key" |
| `conway genesis initial-addr` | "he address for an initial UTxO based on the verification key" |
| `conway genesis initial-txin` | "t the TxIn for an initial UTxO based on the verification key" |
| `conway genesis key-gen-delegate` | "Create a Shelley genesis delegate key pair" |
| `conway genesis key-gen-genesis` | "Create a Shelley genesis key pair" |
| `conway genesis key-gen-utxo` | "Create a Shelley genesis UTxO key pair" |
| `conway genesis key-hash` | "Print the identifier (hash) of a public key" |
| `conway governance committee create-cold-key-resignation-certificate` | "esignation certificate for a Constitutional Committee Member" |
| `conway governance committee create-hot-key-authorization-certificate` | "horization certificate for a Constitutional Committee Member" |
| `conway governance committee key-gen-cold` | "Create a cold key pair for a Constitutional Committee Member" |
| `conway governance committee key-gen-hot` | "Create a hot key pair for a Constitutional Committee Member" |
| `conway governance committee key-hash` | "Print the identifier (hash) of a public key" |
| `conway key convert-byron-genesis-vkey` | "nesis verification key to a Shelley genesis verification key" |
| `conway key convert-itn-bip32-key` | "32) signing key to a corresponding Shelley stake signing key" |
| `conway key convert-itn-extended-key` | "ed) signing key to a corresponding Shelley stake signing key" |
| `conway key convert-itn-key` | "ing or verification key to a corresponding Shelley stake key" |
| `conway node issue-op-cert` | "Issue a node operational certificate" |
| `conway node key-gen` | "e operator's offline key and a new certificate issue counter" |
| `conway node key-gen-KES` | "Create a key pair for a node KES operational key" |
| `conway node key-gen-VRF` | "Create a key pair for a node VRF operational key" |
| `conway node new-counter` | "Create a new certificate issue counter" |
| `conway query committee-state` | "Get the committee state" |
| `conway query constitution` | "Get the constitution" |
| `conway query future-pparams` | "et the protocol parameters that will apply at the next epoch" |
| `conway query gov-state` | "Get the governance state" |
| `conway query pool-state` | "Dump the pool state" |
| `conway query protocol-parameters` | "Get the node's current protocol parameters" |
| `conway query ratify-state` | "Get the ratification state" |
| `conway query slot-number` | "Query slot number for UTC timestamp" |
| `conway query stake-distribution` | "Get the node's current aggregated stake distribution" |
| `conway query stake-pools` | "Get the node's current set of stake pool ids" |
| `conway query treasury` | "Get the treasury value" |
| `conway query tx-mempool` | "Local Mempool info" |
| `conway query tx-mempool info` | "Ask the node about the current mempool's capacity and sizes" |
| `conway query tx-mempool next-tx` | "equests the next transaction from the mempool's current list" |
| `conway query tx-mempool tx-exists` | "Query if a particular transaction exists in the mempool" |
| `conway stake-address build` | "Build a stake address" |
| `conway stake-address deregistration-certificate` | "Create a stake address deregistration certificate" |
| `conway stake-address key-gen` | "Create a stake address key pair" |
| `conway stake-address key-hash` | "Print the hash of a stake address key" |
| `conway stake-address registration-certificate` | "Create a stake address registration certificate" |
| `conway stake-pool deregistration-certificate` | "Create a stake pool deregistration certificate" |
| `conway stake-pool id` | "Build pool id from the offline key" |
| `conway stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `conway transaction assemble` | "Assemble a tx body and witness(es) to form a transaction" |
| `conway transaction build` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `conway transaction build-estimate` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `conway transaction build-raw` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `conway transaction sign` | "Sign a transaction" |
| `conway transaction sign-witness` | "Assemble a tx body and witness(es) to form a transaction" |
| `conway transaction witness` | "Create a transaction witness" |
| `debug` | "Debug commands" |
| `dijkstra` | "Dijkstra era commands" |
| `dijkstra genesis get-ver-key` | "Derive the verification key from a signing key" |
| `dijkstra genesis initial-addr` | "he address for an initial UTxO based on the verification key" |
| `dijkstra genesis initial-txin` | "t the TxIn for an initial UTxO based on the verification key" |
| `dijkstra genesis key-gen-delegate` | "Create a Shelley genesis delegate key pair" |
| `dijkstra genesis key-gen-genesis` | "Create a Shelley genesis key pair" |
| `dijkstra genesis key-gen-utxo` | "Create a Shelley genesis UTxO key pair" |
| `dijkstra genesis key-hash` | "Print the identifier (hash) of a public key" |
| `dijkstra governance committee create-cold-key-resignation-certificate` | "esignation certificate for a Constitutional Committee Member" |
| `dijkstra governance committee create-hot-key-authorization-certificate` | "horization certificate for a Constitutional Committee Member" |
| `dijkstra governance committee key-gen-cold` | "Create a cold key pair for a Constitutional Committee Member" |
| `dijkstra governance committee key-gen-hot` | "Create a hot key pair for a Constitutional Committee Member" |
| `dijkstra governance committee key-hash` | "Print the identifier (hash) of a public key" |
| `dijkstra key convert-byron-genesis-vkey` | "nesis verification key to a Shelley genesis verification key" |
| `dijkstra key convert-itn-bip32-key` | "32) signing key to a corresponding Shelley stake signing key" |
| `dijkstra key convert-itn-extended-key` | "ed) signing key to a corresponding Shelley stake signing key" |
| `dijkstra key convert-itn-key` | "ing or verification key to a corresponding Shelley stake key" |
| `dijkstra node issue-op-cert` | "Issue a node operational certificate" |
| `dijkstra node key-gen` | "e operator's offline key and a new certificate issue counter" |
| `dijkstra node key-gen-BLS` | "Create a key pair for a node BLS operational key" |
| `dijkstra node key-gen-KES` | "Create a key pair for a node KES operational key" |
| `dijkstra node key-gen-VRF` | "Create a key pair for a node VRF operational key" |
| `dijkstra node new-counter` | "Create a new certificate issue counter" |
| `dijkstra query committee-state` | "Get the committee state" |
| `dijkstra query constitution` | "Get the constitution" |
| `dijkstra query future-pparams` | "et the protocol parameters that will apply at the next epoch" |
| `dijkstra query gov-state` | "Get the governance state" |
| `dijkstra query protocol-parameters` | "Get the node's current protocol parameters" |
| `dijkstra query ratify-state` | "Get the ratification state" |
| `dijkstra query slot-number` | "Query slot number for UTC timestamp" |
| `dijkstra query stake-distribution` | "Get the node's current aggregated stake distribution" |
| `dijkstra query stake-pools` | "Get the node's current set of stake pool ids" |
| `dijkstra query treasury` | "Get the treasury value" |
| `dijkstra query tx-mempool` | "Local Mempool info" |
| `dijkstra query tx-mempool info` | "Ask the node about the current mempool's capacity and sizes" |
| `dijkstra query tx-mempool next-tx` | "equests the next transaction from the mempool's current list" |
| `dijkstra query tx-mempool tx-exists` | "Query if a particular transaction exists in the mempool" |
| `dijkstra stake-address build` | "Build a stake address" |
| `dijkstra stake-address deregistration-certificate` | "Create a stake address deregistration certificate" |
| `dijkstra stake-address key-gen` | "Create a stake address key pair" |
| `dijkstra stake-address key-hash` | "Print the hash of a stake address key" |
| `dijkstra stake-address registration-certificate` | "Create a stake address registration certificate" |
| `dijkstra stake-pool deregistration-certificate` | "Create a stake pool deregistration certificate" |
| `dijkstra stake-pool id` | "Build pool id from the offline key" |
| `dijkstra stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `dijkstra sub-transaction assemble` | "-transaction and key witnesses into a signed sub-transaction" |
| `dijkstra sub-transaction build-raw` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `dijkstra sub-transaction sign` | "Sign a sub-transaction" |
| `dijkstra sub-transaction witness` | "Create a sub-transaction key witness" |
| `dijkstra transaction assemble` | "Assemble a tx body and witness(es) to form a transaction" |
| `dijkstra transaction build` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `dijkstra transaction build-estimate` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `dijkstra transaction build-raw` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `dijkstra transaction sign` | "Sign a transaction" |
| `dijkstra transaction sign-witness` | "Assemble a tx body and witness(es) to form a transaction" |
| `dijkstra transaction witness` | "Create a transaction witness" |
| `help` | "Show all help" |
| `key convert-byron-genesis-vkey` | "nesis verification key to a Shelley genesis verification key" |
| `key convert-itn-bip32-key` | "32) signing key to a corresponding Shelley stake signing key" |
| `key convert-itn-extended-key` | "ed) signing key to a corresponding Shelley stake signing key" |
| `key convert-itn-key` | "ing or verification key to a corresponding Shelley stake key" |
| `latest genesis get-ver-key` | "Derive the verification key from a signing key" |
| `latest genesis initial-addr` | "he address for an initial UTxO based on the verification key" |
| `latest genesis initial-txin` | "t the TxIn for an initial UTxO based on the verification key" |
| `latest genesis key-gen-delegate` | "Create a Shelley genesis delegate key pair" |
| `latest genesis key-gen-genesis` | "Create a Shelley genesis key pair" |
| `latest genesis key-gen-utxo` | "Create a Shelley genesis UTxO key pair" |
| `latest genesis key-hash` | "Print the identifier (hash) of a public key" |
| `latest governance committee create-cold-key-resignation-certificate` | "esignation certificate for a Constitutional Committee Member" |
| `latest governance committee create-hot-key-authorization-certificate` | "horization certificate for a Constitutional Committee Member" |
| `latest governance committee key-gen-cold` | "Create a cold key pair for a Constitutional Committee Member" |
| `latest governance committee key-gen-hot` | "Create a hot key pair for a Constitutional Committee Member" |
| `latest governance committee key-hash` | "Print the identifier (hash) of a public key" |
| `latest key convert-byron-genesis-vkey` | "nesis verification key to a Shelley genesis verification key" |
| `latest key convert-itn-bip32-key` | "32) signing key to a corresponding Shelley stake signing key" |
| `latest key convert-itn-extended-key` | "ed) signing key to a corresponding Shelley stake signing key" |
| `latest key convert-itn-key` | "ing or verification key to a corresponding Shelley stake key" |
| `latest node issue-op-cert` | "Issue a node operational certificate" |
| `latest node key-gen` | "e operator's offline key and a new certificate issue counter" |
| `latest node key-gen-KES` | "Create a key pair for a node KES operational key" |
| `latest node key-gen-VRF` | "Create a key pair for a node VRF operational key" |
| `latest node new-counter` | "Create a new certificate issue counter" |
| `latest query committee-state` | "Get the committee state" |
| `latest query constitution` | "Get the constitution" |
| `latest query future-pparams` | "et the protocol parameters that will apply at the next epoch" |
| `latest query gov-state` | "Get the governance state" |
| `latest query pool-state` | "Dump the pool state" |
| `latest query protocol-parameters` | "Get the node's current protocol parameters" |
| `latest query ratify-state` | "Get the ratification state" |
| `latest query slot-number` | "Query slot number for UTC timestamp" |
| `latest query stake-distribution` | "Get the node's current aggregated stake distribution" |
| `latest query stake-pools` | "Get the node's current set of stake pool ids" |
| `latest query treasury` | "Get the treasury value" |
| `latest query tx-mempool` | "Local Mempool info" |
| `latest query tx-mempool info` | "Ask the node about the current mempool's capacity and sizes" |
| `latest query tx-mempool next-tx` | "equests the next transaction from the mempool's current list" |
| `latest query tx-mempool tx-exists` | "Query if a particular transaction exists in the mempool" |
| `latest stake-address build` | "Build a stake address" |
| `latest stake-address deregistration-certificate` | "Create a stake address deregistration certificate" |
| `latest stake-address key-gen` | "Create a stake address key pair" |
| `latest stake-address key-hash` | "Print the hash of a stake address key" |
| `latest stake-address registration-certificate` | "Create a stake address registration certificate" |
| `latest stake-pool deregistration-certificate` | "Create a stake pool deregistration certificate" |
| `latest stake-pool id` | "Build pool id from the offline key" |
| `latest stake-pool registration-certificate` | "Create a stake pool registration certificate" |
| `latest transaction assemble` | "Assemble a tx body and witness(es) to form a transaction" |
| `latest transaction build` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `latest transaction build-estimate` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `latest transaction build-raw` | " body. See nested [] notation above for details.[0;22;23;24m" |
| `latest transaction sign` | "Sign a transaction" |
| `latest transaction sign-witness` | "Assemble a tx body and witness(es) to form a transaction" |
| `latest transaction witness` | "Create a transaction witness" |
| `legacy` | "Legacy commands" |
| `legacy genesis` | "Genesis block commands" |
| `legacy genesis get-ver-key` | "Derive the verification key from a signing key" |
| `legacy genesis initial-addr` | "he address for an initial UTxO based on the verification key" |
| `legacy genesis initial-txin` | "t the TxIn for an initial UTxO based on the verification key" |
| `legacy genesis key-gen-delegate` | "Create a Shelley genesis delegate key pair" |
| `legacy genesis key-gen-genesis` | "Create a Shelley genesis key pair" |
| `legacy genesis key-gen-utxo` | "Create a Shelley genesis UTxO key pair" |
| `legacy genesis key-hash` | "Print the identifier (hash) of a public key" |
| `node issue-op-cert` | "Issue a node operational certificate" |
| `node key-gen` | "e operator's offline key and a new certificate issue counter" |
| `node key-gen-KES` | "Create a key pair for a node KES operational key" |
| `node key-gen-VRF` | "Create a key pair for a node VRF operational key" |
| `node new-counter` | "Create a new certificate issue counter" |
| `query pool-state` | "Dump the pool state" |
| `query protocol-parameters` | "Get the node's current protocol parameters" |
| `query slot-number` | "Query slot number for UTC timestamp" |
| `query stake-distribution` | "Get the node's current aggregated stake distribution" |
| `query stake-pools` | "Get the node's current set of stake pool ids" |
| `query tx-mempool` | "Local Mempool info" |
| `query tx-mempool info` | "Ask the node about the current mempool's capacity and sizes" |
| `query tx-mempool next-tx` | "equests the next transaction from the mempool's current list" |
| `query tx-mempool tx-exists` | "Query if a particular transaction exists in the mempool" |
| `version` | "Show the cardano-cli version" |

## Different flags with the same metavar and help text

| Where | Finding |
|---|---|
| `"Cold Native or Plutus script file hash (hex-encoded). Obtain it with "cardano-cli hash script ..."."` | --add-cc-cold-script-hash, --cc-hot-script-hash, --cold-script-hash, --drep-script-hash, --remove-cc-cold-script-hash |
| `"Constitutional Committee cold key (hex-encoded)."` | --add-cc-cold-verification-key, --cold-verification-key, --remove-cc-cold-verification-key |
| `"Constitutional Committee hot key (hex-encoded)."` | --cc-hot-verification-key, --hot-key, --hot-verification-key |
| `"Constitutional Committee key hash (hex-encoded)."` | --add-cc-cold-verification-key-hash, --cc-hot-key-hash, --cold-verification-key-hash, --hot-key-hash, --hot-verification-key-hash, --remove-cc-cold-verification-key-hash |
| `"DEPRECATED. This argument has no effect."` | --testnet-magic, --tx-in-count, --tx-out-count |
| `"Filepath of Byron update proposal."` | --filepath, --proposal-filepath |
| `"Filepath of the Constitutional Committee cold key."` | --add-cc-cold-verification-key-file, --cold-verification-key-file, --remove-cc-cold-verification-key-file |
| `"Filepath of the Constitutional Committee hot key."` | --cc-hot-verification-key-file, --hot-key-file, --hot-verification-key-file |
| `"Filepath of the staking script."` | --deposit-return-stake-script-file, --funds-receiving-stake-script-file, --stake-script-file |
| `"Filepath of the staking verification key."` | --deposit-return-stake-verification-key-file, --funds-receiving-stake-verification-key-file, --stake-verification-key-file |
| `"Inline datum present at transaction input."` | --spending-reference-tx-in-inline-datum-present, --tx-in-inline-datum-present |
| `"Non-existent file to write the signing key to."` | --secret, --to |
| `"Query for all DReps."` | --all-dreps, --all-spos |
| `"Specify a plutus script v2 reference script."` | --certificate-plutus-script-v2, --mint-plutus-script-v2, --spending-plutus-script-v2, --withdrawal-plutus-script-v2 |
| `"Specify a plutus script v3 reference script."` | --certificate-plutus-script-v3, --mint-plutus-script-v3, --proposal-plutus-script-v3, --spending-plutus-script-v3, --vote-plutus-script-v3, --withdrawal-plutus-script-v3 |
| `"Specify a plutus script v4 reference script."` | --certificate-plutus-script-v4, --guard-plutus-script-v4, --mint-plutus-script-v4, --proposal-plutus-script-v4, --spending-plutus-script-v4, --vote-plutus-script-v4, --withdrawal-plutus-script-v4 |
| `"Specify the Conway era"` | --conway, --conway-era |
| `"Stake verification key (Bech32 or hex-encoded)."` | --deposit-return-stake-verification-key, --funds-receiving-stake-verification-key |
| `"Stake verification key hash (hex-encoded)."` | --deposit-return-stake-key-hash, --funds-receiving-stake-key-hash, --stake-key-hash |
| `"Target stake address (bech32 format)."` | --deposit-return-stake-address, --funds-receiving-stake-address, --stake-address |
| `"The script datum file. The file has to be in CBOR format."` | --spending-reference-tx-in-datum-cbor-file, --tx-in-datum-cbor-file |
| `"The script datum file. The file must follow the detailed JSON schema for script data."` | --spending-reference-tx-in-datum-file, --tx-in-datum-file |
| `"The script datum. There is no schema: (almost) any JSON value is supported, including top-level strings and numbers."` | --spending-reference-tx-in-datum-value, --tx-in-datum-value |
| `"The script redeemer file. The file has to be in CBOR format."` | --certificate-redeemer-cbor-file, --certificate-reference-tx-in-redeemer-cbor-file, --mint-redeemer-cbor-file, --mint-reference-tx-in-redeemer-cbor-file, --proposal-redeemer-cbor-file, --proposal-reference-tx-in-redeemer-cbor-file, --spending-reference-tx-in-redeemer-cbor-file, --tx-in-redeemer-cbor-file, --vote-redeemer-cbor-file, --vote-reference-tx-in-redeemer-cbor-file, --withdrawal-redeemer-cbor-file, --withdrawal-reference-tx-in-redeemer-cbor-file |
| `"The script redeemer file. The file must follow the detailed JSON schema for script data."` | --certificate-redeemer-file, --certificate-reference-tx-in-redeemer-file, --mint-redeemer-file, --mint-reference-tx-in-redeemer-file, --proposal-reference-tx-in-redeemer-file, --spending-reference-tx-in-redeemer-file, --tx-in-redeemer-file, --vote-redeemer-file, --vote-reference-tx-in-redeemer-file, --withdrawal-redeemer-file, --withdrawal-reference-tx-in-redeemer-file |
| `"The script redeemer value. There is no schema: (almost) any JSON value is supported, including top-level strings and numbers."` | --certificate-redeemer-value, --certificate-reference-tx-in-redeemer-value, --mint-redeemer-value, --mint-reference-tx-in-redeemer-value, --proposal-redeemer-value, --proposal-reference-tx-in-redeemer-value, --spending-reference-tx-in-redeemer-value, --tx-in-redeemer-value, --vote-redeemer-value, --vote-reference-tx-in-redeemer-value, --withdrawal-redeemer-value, --withdrawal-reference-tx-in-redeemer-value |
| `"The time and space units needed by the script."` | --certificate-execution-units, --certificate-reference-tx-in-execution-units, --guard-execution-units, --mint-execution-units, --mint-reference-tx-in-execution-units, --proposal-execution-units, --proposal-reference-tx-in-execution-units, --spending-reference-tx-in-execution-units, --tx-in-execution-units, --vote-execution-units, --vote-reference-tx-in-execution-units, --withdrawal-execution-units, --withdrawal-reference-tx-in-execution-units |
| `"TxId#TxIx - Specify a reference input. The reference input must have a plutus reference script attached."` | --certificate-tx-in-reference, --mint-tx-in-reference, --proposal-tx-in-reference, --spending-tx-in-reference, --vote-tx-in-reference, --withdrawal-tx-in-reference |
| `"TxId#TxIx - Specify a reference input. The reference input must have a simple reference script attached."` | --simple-minting-script-tx-in-reference, --simple-script-tx-in-reference |
| `"TxId#TxIx"` | --tx-in, --tx-in-collateral |
| `"URL pointing to the JSON Metadata file to hash. Supported schemes are: file, http, https, ipfs."` | --drep-metadata-url, --pool-metadata-url |
