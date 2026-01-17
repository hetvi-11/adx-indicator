import pandas as pd
import numpy as np


def calculate_adx(df, period=14):
    df = df.copy()

    # Previous values
    df['PrevClose'] = df['Close'].shift(1)
    df['PrevHigh'] = df['High'].shift(1)
    df['PrevLow'] = df['Low'].shift(1)

    # TR
    df['TR'] = np.maximum(
        df['High'] - df['Low'],
        np.maximum(
            abs(df['High'] - df['PrevClose']),
            abs(df['Low'] - df['PrevClose'])
        )
    ).round(2)

    # DM
    up_move = df['High'] - df['PrevHigh']
    down_move = df['PrevLow'] - df['Low']

    df['+DM1'] = np.where(
        (up_move > down_move) & (up_move > 0),
        up_move,
        0
    ).round(2)

    df['-DM1'] = np.where(
        (down_move > up_move) & (down_move > 0),
        down_move,
        0
    ).round(2)

    df['TR14'] = np.nan
    df['+DM14'] = np.nan
    df['-DM14'] = np.nan

    # Day 14 
    df.loc[period - 1, 'TR14'] = df['TR'].iloc[:period].sum().round(2)
    df.loc[period - 1, '+DM14'] = df['+DM1'].iloc[:period].sum().round(2)
    df.loc[period - 1, '-DM14'] = df['-DM1'].iloc[:period].sum().round(2)

    for i in range(period, len(df)):
        df.loc[i, 'TR14'] = (
            df.loc[i - 1, 'TR14']
            - (df.loc[i - 1, 'TR14'] / period)
            + df.loc[i, 'TR']
        ).round(2)

        df.loc[i, '+DM14'] = (
            df.loc[i - 1, '+DM14']
            - (df.loc[i - 1, '+DM14'] / period)
            + df.loc[i, '+DM1']
        ).round(2)

        df.loc[i, '-DM14'] = (
            df.loc[i - 1, '-DM14']
            - (df.loc[i - 1, '-DM14'] / period)
            + df.loc[i, '-DM1']
        ).round(2)

    # DI
    df['+DI14'] = (100 * df['+DM14'] / df['TR14']).round(2)
    df['-DI14'] = (100 * df['-DM14'] / df['TR14']).round(2)

    # DX
    df['DI14_Diff'] = abs(df['+DI14'] - df['-DI14']).round(2)
    df['DI14_Sum'] = abs(df['+DI14'] + df['-DI14']).round(2)
    df['DX'] = (100 * df['DI14_Diff'] / df['DI14_Sum']).round(2)

    # ADX
    df['ADX'] = np.nan
    first_adx = 2 * period - 1

    df.loc[first_adx, 'ADX'] = df['DX'].iloc[period:first_adx + 1].mean().round(2)

    for i in range(first_adx + 1, len(df)):
        df.loc[i, 'ADX'] = (
            (df.loc[i - 1, 'ADX'] * (period - 1) + df.loc[i, 'DX']) / period
        ).round(2)

    return df[[
    'DateTime',
    'Open', 'High', 'Low', 'Close',
    'TR', '+DM1', '-DM1',
    'TR14', '+DM14', '-DM14',
    '+DI14', '-DI14',
    'DI14_Diff', 'DI14_Sum',
    'DX', 'ADX'
]]

