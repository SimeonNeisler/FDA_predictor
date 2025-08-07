import pandas as pd
import requests
import math

from .admin_table import administration_table

class FdaScraper:
    def __init__(self, alpha_vantage_key):
        self.base_url = "https://api.fda.gov/drug/drugsfda.json"
        self.alpha_vantage_key = alpha_vantage_key

    def drop_na_designations(self, df):
        """Drop entries that have 'N/A' in orphan drug, breakthrough, accelerated approval, or fast track designation fields"""
        designation_columns = [
            'Orphan Drug Designation',
            'Breakthrough Therapy Designation', 
            'Accelerated Approval',
            'Fast Track Designation'
        ]
        
        for col in designation_columns:
            df = df[df[col] != "N/A"]
        
        return df

    def drop_non_sql_columns(self, df):
        """Drop columns that don't match SQL table fields"""
        sql_field_mappings = {
            'Proprietary Name': 'drug_name',
            'Applicant': 'company_name', 
            'FDA Approval Date': 'decision_date',
            'Orphan Drug Designation': 'orphan_drug',
            'Breakthrough Therapy Designation': 'breakthrough',
            'Accelerated Approval': 'accelerated_approval',
            'Fast Track Designation': 'fast_track',
            'Review Designation': 'priority_review',
            'NDA/BLA': 'application_type'
        }
        
        columns_to_keep = list(sql_field_mappings.keys())
        existing_columns = [col for col in columns_to_keep if col in df.columns]
        
        return df[existing_columns]

    def map_company_to_ticker(self, df):
        """Map company names to ticker symbols using Alpha Vantage API"""
        import time
        
        def get_ticker_from_api(company_name):
            if pd.isna(company_name) or not self.alpha_vantage_key:
                return None
                
            try:
                url = "https://www.alphavantage.co/query"
                params = {
                    'function': 'SYMBOL_SEARCH',
                    'keywords': company_name,
                    'apikey': self.alpha_vantage_key
                }
                
                response = requests.get(url, params=params)
                data = response.json()
                
                if 'bestMatches' in data and len(data['bestMatches']) > 0:
                    return data['bestMatches'][0]['1. symbol']
                
                return None
                
            except Exception as e:
                print(f"Error fetching ticker for {company_name}: {e}")
                return None
        
        def get_ticker_cached(company_name, cache):
            if company_name in cache:
                return cache[company_name]
                
            ticker = get_ticker_from_api(company_name)
            cache[company_name] = ticker
            
            time.sleep(0.2)  # Rate limiting
            return ticker
        
        if 'Applicant' in df.columns and self.alpha_vantage_key:
            ticker_cache = {}
            df['sponsor_ticker'] = df['Applicant'].apply(
                lambda x: get_ticker_cached(x, ticker_cache)
            )
        else:
            print("Alpha Vantage API key required for ticker mapping")
            df['sponsor_ticker'] = None
        
        return df

    def fetch_data(self):
        return

    def file_pipeline(self, file_path):
        df = pd.read_csv(file_path, keep_default_na = False)
        filtered_df = self.drop_na_designations(df)
        filtered_df = self.drop_non_sql_columns(filtered_df)
        print(filtered_df.head)


    def pipeline(self, file_path):
        initial_dataframe = pd.read_csv(file_path)
        filtered_dataframe = self.drop_na_designations(initial_dataframe)