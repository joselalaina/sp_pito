from algosdk import account, mnemonic, transaction
from algosdk.transaction import AssetTransferTxn

# Remarque : vous devez installer le module py-algorand-sdk si ce n'est pas déjà fait.
# Utilisez `pip install py-algorand-sdk`.

def create_account():
    private_key, address = account.generate_account()
    return private_key, address

def main():
    # Générez les clés pour les comptes A et B
    private_key_A, address_A = create_account()
    private_key_B, address_B = create_account()

    # Configurez le client Algorand (Testnet)
    algod_address = "https://testnet-algorand.api.purestake.io/ps2"
    algod_token = "your-api-token"
    algod_client = algod.AlgodClient(algod_token, algod_address)

    # Définissez l'ID d'actif pour l'ASA
    asset_id = 12345678  # Remplacez par l'ID de votre ASA MAFI_EXAM_2023

    # Créez une transaction pour que A envoie 5 Algos à B
    amount_A_to_B = 5 * 1000000  # 5 Algos (en microAlgos)
    txn_A_to_B = transaction.PaymentTxn(address_A, 1000, None, address_B, amount_A_to_B, asset_id=asset_id)

    # Créez une transaction pour que B envoie 2 unités de MAFI_EXAM_2023 à A
    amount_B_to_A = 2
    txn_B_to_A = AssetTransferTxn(
        sender=address_B,
        sp=params,
        receiver=address_A,
        amt=amount_B_to_A,
        index=asset_id,
    )

    # Signez les transactions avec les clés privées
    signed_txn_A_to_B = txn_A_to_B.sign(private_key_A)
    signed_txn_B_to_A = txn_B_to_A.sign(private_key_B)

    # Créez un groupe de transactions atomiques
    gid = transaction.calculate_group_id([signed_txn_A_to_B, signed_txn_B_to_A])

    # Assignez le groupe ID à chaque transaction
    signed_txn_A_to_B.group = gid
    signed_txn_B_to_A.group = gid

    # Soumettez les transactions au réseau
    txns = [signed_txn_A_to_B, signed_txn_B_to_A]
    try:
        transaction.send_reliable_transactions(algod_client, txns)
        print("Transfert atomique réussi !")
    except Exception as e:
        print(f"Erreur lors du transfert atomique : {e}")

if __name__ == "__main__":
    main()
