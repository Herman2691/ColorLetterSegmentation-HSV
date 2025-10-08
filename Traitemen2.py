import cv2
import numpy as np
import os
import glob
import matplotlib.pyplot as plt

# ============================
# 🔧 Plages HSV pour chaque couleur
PLAGES_COULEUR = {
    "lettre_ROUGE": ((0, 100, 100), (10, 255, 255)),
    "lettre_ORANGE": ((5, 80, 80), (25, 255, 255)),
    "lettre_VERT": ((50, 100, 100), (70, 255, 255)),
    "lettre_BLEU": ((100, 100, 100), (130, 255, 255)),
    "lettre_BLANC": ((0, 0, 200), (180, 30, 255))  # Pour les lettres blanches sur fond sombre
}

NOYAU_MORPHOLOGIQUE = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

# ============================
def afficher_images(titre, images_a_afficher):
    n = len(images_a_afficher)
    cols = min(n, 5)
    rows = (n + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(4 * cols, 4 * rows))
    axes = axes.flatten() if n > 1 else [axes]
    for i, (titre_img, img) in enumerate(images_a_afficher):
        if i >= len(axes): continue
        if len(img.shape) == 3:
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            axes[i].imshow(img_rgb)
        else:
            axes[i].imshow(img, cmap='gray')
        axes[i].set_title(titre_img)
        axes[i].axis('off')
    for i in range(n, len(axes)):
        fig.delaxes(axes[i])
    fig.suptitle(titre)
    plt.tight_layout()
    plt.show()

# ============================
def traiter_image(chemin_image):
    nom_fichier = os.path.basename(chemin_image)
    image = cv2.imread(chemin_image)
    if image is None:
        print(f"Erreur : Impossible de lire {chemin_image}")
        return

    image_lisse = cv2.GaussianBlur(image, (5, 5), 0)
    image_hsv = cv2.cvtColor(image_lisse, cv2.COLOR_BGR2HSV)
    images_resultats = [("Image originale", image)]

    for nom_lettre, (hsv_min, hsv_max) in PLAGES_COULEUR.items():
        masque = cv2.inRange(image_hsv, np.array(hsv_min), np.array(hsv_max))
        masque_nettoye = cv2.morphologyEx(masque, cv2.MORPH_CLOSE, NOYAU_MORPHOLOGIQUE)
        lettre_segmente = cv2.bitwise_and(image, image, mask=masque_nettoye)

        contours, _ = cv2.findContours(masque_nettoye, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        lettre_recadree = lettre_segmente
        if contours:
            contour_max = max(contours, key=cv2.contourArea)
            if cv2.contourArea(contour_max) > 50:
                x, y, w, h = cv2.boundingRect(contour_max)
                lettre_recadree = lettre_segmente[y:y+h, x:x+w]

        nom_base = os.path.splitext(nom_fichier)[0]
        nom_sortie = f"segmente_{nom_base}_{nom_lettre}.png"
        cv2.imwrite(nom_sortie, lettre_recadree)
        print(f"✅ Lettre extraite : {nom_sortie}")

        images_resultats.append((f"Masque HSV: {nom_lettre}", masque_nettoye))
        images_resultats.append((f"Résultat segmenté: {nom_lettre}", lettre_recadree))

    afficher_images(f"Chaîne de Traitement pour : {nom_fichier}", images_resultats)

# ============================
# 🔁 Traitement de toutes les images du dossier
def traiter_dossier(dossier_images):
    extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp']
    chemins_images = []
    for ext in extensions:
        chemins_images.extend(glob.glob(os.path.join(dossier_images, ext)))
    if not chemins_images:
        print("Aucune image trouvée.")
        return
    for chemin in chemins_images:
        traiter_image(chemin)

# ============================
# 🔧 À MODIFIER : chemin du dossier contenant les images
dossier_test = "images"  # Remplace par ton dossier
traiter_dossier(dossier_test)
