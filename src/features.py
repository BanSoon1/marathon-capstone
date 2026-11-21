import pandas as pd


def load_data(path):
    return pd.read_csv(path)


def clean_data(df):
    # 只保留需要的列
    df_clean = df[['km4week', 'sp4week', 'Category', 'MarathonTime']].copy()

    # 删掉 Category 有缺失值的行
    df_clean = df_clean.dropna(subset=['Category'])

    # 删掉 sp4week 异常值（正常配速应该在 8 到 20 之间）
    df_clean = df_clean[df_clean['sp4week'] < 20]

    # 把 Category 文字变成数字（One-Hot Encoding）
    df_clean = pd.get_dummies(df_clean, columns=['Category'])

    return df_clean
