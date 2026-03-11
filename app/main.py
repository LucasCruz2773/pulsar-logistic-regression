from fastapi import FastAPI
from sklearn.preprocessing import StandardScaler
import pandas as pd
import uvicorn
from pydantic import BaseModel
import joblib

# Criar instância da API
app = FastAPI(title='API de Classificação de Pulsar', description='API para classificar se um pulsar é um pulsar ou não')

# Criar classe dos dados do request
class Pulsar(BaseModel):
    mean_of_the_integrated_profile: float
    standard_deviation_of_the_integrated_profile: float
    excess_kurtosis_of_the_integrated_profile: float
    skewness_of_the_integrated_profile: float
    mean_of_the_DM_curve: float
    standard_deviation_of_the_DM_curve: float
    excess_kurtosis_of_the_DM_curve: float
    skewness_of_the_DM_curve: float

# Carregar o modelo
model = joblib.load('pulsar_model.pkl')
scaler = StandardScaler()


# Criar rota para prever a qualidade da fruta
@app.post('/classify')
async def predict(data: Pulsar):
    # Converter o request para um DataFrame
    input_features = [[data.mean_of_the_integrated_profile, data.standard_deviation_of_the_integrated_profile, data.excess_kurtosis_of_the_integrated_profile, data.skewness_of_the_integrated_profile, data.mean_of_the_DM_curve, data.standard_deviation_of_the_DM_curve, data.excess_kurtosis_of_the_DM_curve, data.skewness_of_the_DM_curve]]
    # Prever a qualidade da fruta
    y_pred = model.predict(input_features)[0].astype(int)

    # Se for Good, retornar a probabilidade de Good, se for Bad, retornar a probabilidade de Bad
    y_proba = model.predict_proba(input_features)[0][y_pred].astype(float)
    
    return {'pulsar': 'Pulsar' if y_pred == 1 else 'Não Pulsar', 'probability': y_proba}