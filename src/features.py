import pandas as pd


def load_data(path):
    return pd.read_csv(path)


def clean_data(df):
    # 只保留需要的列（包含 Wall21）
    df_clean = df[['km4week', 'sp4week', 'Category', 'Wall21', 'MarathonTime']].copy()

    # 把 Wall21 的 ' - ' 换成空值，然后转换成数字
    df_clean['Wall21'] = df_clean['Wall21'].replace(' -   ', float('nan'))
    df_clean['Wall21'] = pd.to_numeric(df_clean['Wall21'], errors='coerce')

    # 删掉 Category 或 Wall21 有缺失值的行
    df_clean = df_clean.dropna(subset=['Category', 'Wall21'])

    # 删掉 sp4week 异常值（正常配速应该在 8 到 20 之间）
    df_clean = df_clean[df_clean['sp4week'] < 20]

    # 新增特征：wall21_double = Wall21 × 2（半程时间 × 2 = 预估全程时间）
    df_clean['wall21_double'] = df_clean['Wall21'] * 2

    # 把 Category 文字变成数字（One-Hot Encoding）
    df_clean = pd.get_dummies(df_clean, columns=['Category'])

    return df_clean
