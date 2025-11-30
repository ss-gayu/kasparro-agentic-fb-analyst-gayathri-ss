import pandas as pd
import os
from pathlib import Path

class DataAgent:
    def __init__(self, csv_path=None):
        cfg_path = Path("config/config.yaml")
        self.csv_path = csv_path or os.environ.get("DATA_CSV") or "data/sample_fb_ads.csv"

    def load_and_summarize(self):
        df = pd.read_csv(self.csv_path, parse_dates=['date'])
        
        summary = {}
        summary['n_rows'] = len(df)
        summary['by_campaign'] = df.groupby('campaign_name').agg(
            spend=('spend','sum'),
            impressions=('impressions','sum'),
            clicks=('clicks','sum'),
            ctr=('ctr','mean'),
            purchases=('purchases','sum'),
            revenue=('revenue','sum'),
            roas=('roas','mean')
        ).reset_index().to_dict(orient='records')
      
        low_ctr = df.groupby('campaign_name').agg(ctr=('ctr','mean')).reset_index()
        low_ctr = low_ctr.sort_values('ctr').head(5)
        summary['low_ctr_campaigns'] = low_ctr.to_dict(orient='records')
        return summary
