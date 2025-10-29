import numpy as np
import pandas as pd
import json
from sklearn import set_config
import os
import sys

def run_preprocessing(input_path, output_path_csv):
    # Reprodutibilidade
    RNG_SEED = 42
    np.random.seed(RNG_SEED)
    set_config(transform_output='pandas')

    # Carrega os dados brutos do JSON de entrada
    with open(input_path, 'r') as f:
        raw_data = json.load(f)
    df_ITU_693 = pd.DataFrame(raw_data)

    df_ITU_693 = df_ITU_693.dropna().drop_duplicates()
    df_ITU_693['timestamp'] = pd.to_datetime(df_ITU_693['timestamp'], utc=True, errors='coerce')
    df_ITU_693 = df_ITU_693.sort_values('timestamp').reset_index(drop=True)

    uniq_counts = df_ITU_693.groupby('resource')['value'].nunique()
    valid_resources = uniq_counts[uniq_counts > 1].index
    df_ITU_693 = df_ITU_693[df_ITU_693['resource'].isin(valid_resources)].reset_index(drop=True)
    df_ITU_693.loc[df_ITU_693['value'] > 1e8, 'value'] = 0

    df_pivotada = (df_ITU_693
                   .pivot(index='timestamp', columns='resource', values='value')
                   .sort_index()
                   .ffill())

    df_pivotada.index = pd.to_datetime(df_pivotada.index, utc=True, errors='coerce')
    df_pivotada = df_pivotada.sort_index()
    df_pivotada = df_pivotada.drop(columns=[
        'lon', 'Vibracao',
        'FlexAnalogue4_1', 'FlexAnalogue4_2',
        'FlexAnalogue6_1', 'FlexAnalogue6_2',
        'FlexAnalogue7_1', 'FlexAnalogue7_2'
    ], errors='ignore')

    num_cols = df_pivotada.select_dtypes(include=['number']).columns.tolist()
    df_pivotada[num_cols] = df_pivotada[num_cols].fillna(df_pivotada[num_cols].mean())

    def granularizar_tempo(df):
        if not isinstance(df.index, pd.DatetimeIndex):
            raise TypeError("granularizar_tempo requer DateTimeIndex no index do DataFrame.")
        out = df.copy()
        idx = out.index
        
        # Features de tempo existentes
        out['hora'] = idx.hour
        out['dia_da_semana'] = idx.dayofweek
        out['mes'] = idx.month
        out['minuto'] = idx.minute
        out['segundo'] = idx.second
        out['dia'] = idx.day
        out['dia_do_ano'] = idx.dayofyear
        out['semana'] = idx.isocalendar().week.astype(int)
        out['trimestre'] = idx.quarter
        out['é_fim_de_semana'] = out['dia_da_semana'].isin([5, 6]).astype(int)
        out['periodo_dia'] = pd.cut(
            out['hora'],
            bins=[-1, 5, 12, 18, 23],
            labels=['madrugada', 'manhã', 'tarde', 'noite'],
            ordered=False # Usar 'ordered=False' para evitar problemas com cat.codes
        )

        periodo_map = {'madrugada': 0, 'manhã': 1, 'tarde': 2, 'noite': 3}
        out['periodo_dia'] = out['periodo_dia'].map(periodo_map)

        return out

    df_processado = granularizar_tempo(df_pivotada)

    # Salvar o DataFrame processado em CSV
    df_processado.to_csv(output_path_csv, index=True)
    print(f"Dados processados salvos em: {output_path_csv}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Muitos argumentos!")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    run_preprocessing(input_file, output_file)