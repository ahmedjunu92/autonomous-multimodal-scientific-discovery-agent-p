"""CSV statistics computed in Python, not by the AI model."""
import pandas as pd

def analyse_csv(path, max_columns=15):
    df = pd.read_csv(path)
    lines = [f"Rows: {len(df)}; columns: {len(df.columns)}"]
    numeric = df.select_dtypes("number").iloc[:, :max_columns]
    for name in numeric.columns:
        s = numeric[name].dropna()
        if len(s):
            lines.append(f"{name}: n={len(s)}, mean={s.mean():.4g}, min={s.min():.4g}, max={s.max():.4g}")
    if numeric.shape[1] > 1 and len(numeric) > 2:
        corr = numeric.corr()
        cols = list(corr.columns)
        pairs = [(a, b, corr.loc[a, b]) for i, a in enumerate(cols) for b in cols[i + 1:] if pd.notna(corr.loc[a, b])]
        for a, b, r in sorted(pairs, key=lambda x: -abs(x[2]))[:5]:
            lines.append(f"Correlation {a} vs {b}: r={r:.2f} (not proof of cause)")
    if numeric.empty:
        lines.append("No numeric columns found.")
    return "\n".join(lines)
