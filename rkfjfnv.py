from cryptography.fernet import Fernet


key = kfnjcncncncncnc
cipher = Fernet(key)


mot_de_passe_chiffre = hshdjcjcjcjckc


mot_de_passe_dechiffre = cipher.decrypt(mot_de_passe_chiffre)
print("Mot de passe original :", mot_de_passe_dechiffre.decode())