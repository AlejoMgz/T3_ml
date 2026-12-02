from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "dataset_medico_ampliado.csv"
MODELO_PATH = BASE_DIR / "models" / "modelo_random_forest_ampliado.pkl"


def log(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def main():
    if not DATASET_PATH.exists():
        log("ERROR")
        print(f"No se encontró el dataset: {DATASET_PATH}")
        print("Ejecuta primero: python 1.Crear_Dataset_Mejorado.py")
        raise SystemExit(1)

    log("1. CARGA DEL DATASET AMPLIADO")
    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset cargado: {df.shape[0]} filas, {df.shape[1]} columnas")

    log("2. PREPARACIÓN DE DATOS")
    X = df.drop("diagnostico", axis=1)
    y = df["diagnostico"]

    print(f"Features utilizadas ({len(X.columns)}):")
    for i, col in enumerate(X.columns, 1):
        print(f"   {i}. {col}")
    print(f"\nClases objetivo: {sorted(y.unique())}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    print(f"Split: Train {X_train.shape[0]} | Test {X_test.shape[0]}")

    log("3. ENTRENAMIENTO DEL MODELO")
    model = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    print("Modelo entrenado")

    log("4. EVALUACIÓN")
    y_pred = model.predict(X_test)
    accuracy = model.score(X_test, y_test)
    print(f"Accuracy: {accuracy:.4f} ({accuracy * 100:.2f}%)")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    print("Matriz de confusión:")
    print(confusion_matrix(y_test, y_pred))

    log("5. IMPORTANCIA DE VARIABLES")
    imp_df = pd.DataFrame({
        "Feature": X.columns,
        "Importancia (%)": (model.feature_importances_ * 100).round(2),
    }).sort_values("Importancia (%)", ascending=False)
    print(imp_df.head(15).to_string(index=False))

    log("6. GUARDANDO MODELO")
    MODELO_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODELO_PATH)
    print(f"Modelo guardado en: {MODELO_PATH}")


if __name__ == "__main__":
    main()
