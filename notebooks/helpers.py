from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, confusion_matrix
from sklearn.inspection import permutation_importance
import pandas as pd


def evaluation(nom, scenario, cibletest, prediction, probabilite):

    accuracy = accuracy_score(cibletest, prediction)
    f1 = f1_score(cibletest, prediction)
    auc = roc_auc_score(cibletest, probabilite)

    print(nom, scenario, "Accuracy :", round(accuracy, 3))
    print(nom, scenario, "F1-score :", round(f1, 3))
    print(nom, scenario, "ROC-AUC :", round(auc, 3))

    return {
        "modele": nom,
        "accuracy": accuracy,
        "f1": f1,
        "rocauc": auc
    }


def matrice(scenario, cibletest, prediction, fichier):

    resultat = confusion_matrix(cibletest, prediction)

    print(scenario, resultat)

    pd.DataFrame(
        resultat,
        index=["vrai_a_l_heure", "vrai_en_retard"],
        columns=["predit_a_l_heure", "predit_en_retard"]
    ).to_csv(fichier)

    return resultat


def importance(modele, xtest, cibletest, scenario, fichier):

    resultat = permutation_importance(
        modele,
        xtest,
        cibletest,
        n_repeats=10,
        random_state=42,
        scoring="roc_auc"
    )

    tableau = pd.DataFrame({
        "colonne": xtest.columns,
        "importance": resultat.importances_mean
    })

    tableau = tableau.sort_values("importance", ascending=False)

    print("Variables importantes", scenario)
    print(tableau.head(10))

    tableau.to_csv(fichier, index=False)

    return tableau
