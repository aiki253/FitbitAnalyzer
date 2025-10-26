import fitbit
from ast import literal_eval
from dotenv import load_dotenv
import os
from pathlib import Path
from datetime import datetime
import csv
import argparse

load_dotenv()

CLIENT_ID = os.getenv("FITBIT_CLIENT_ID")
CLIENT_SECRET = os.getenv("FITBIT_CLIENT_SECRET")

def load_token(participant_id):
    """指定した参加者のトークンを読み込む"""
    token_file = Path(__file__).parent / "config" / "tokens" / f"participant_{participant_id}.txt"
    
    if not token_file.exists():
        raise FileNotFoundError(f"Token file not found: {token_file}")
    
    with open(token_file, 'r') as f:
        token_dict = literal_eval(f.read())
    
    return token_dict, token_file

def update_token_factory(token_file):
    """トークン更新用のコールバック関数を生成"""
    def update_token(token):
        with open(token_file, 'w') as f:
            f.write(str(token))
        print(f"Token updated: {token_file.name}")
    return update_token

def get_heart_rate_data(participant_id, date=None):
    """心拍数データを取得"""
    # トークン読み込み
    token_dict, token_file = load_token(participant_id)
    
    # Fitbitクライアント初期化
    client = fitbit.Fitbit(
        CLIENT_ID,
        CLIENT_SECRET,
        access_token=token_dict['access_token'],
        refresh_token=token_dict['refresh_token'],
        refresh_cb=update_token_factory(token_file)
    )
    
    # 日付指定がなければ今日
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    
    print(f"Fetching heart rate data for participant {participant_id} on {date}...")
    
    # データ取得
    hr_data = client.intraday_time_series(
        'activities/heart',
        base_date=date,
        detail_level='1min'
    )
    
    return hr_data, date

def save_to_csv(participant_id, date, hr_data):
    """CSVに保存"""
    # 出力ディレクトリ作成
    output_dir = Path(__file__).parent / "output" / f"participant_{participant_id}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # ファイル名生成
    timestamp = datetime.now().strftime('%Y%m%d_%H%M')
    filename = output_dir / f"{timestamp}_heartrate.csv"
    
    # データ抽出
    dataset = hr_data.get('activities-heart-intraday', {}).get('dataset', [])
    
    if not dataset:
        print("No heart rate data available")
        return None
    
    # CSV書き込み
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp', 'heart_rate'])
        
        for record in dataset:
            timestamp = f"{date} {record['time']}"
            writer.writerow([timestamp, record['value']])
    
    print(f"✓ Saved: {filename}")
    print(f"  Total records: {len(dataset)}")
    
    return filename

def main():
    parser = argparse.ArgumentParser(description='Fetch heart rate data from Fitbit')
    parser.add_argument('--participant', required=True, help='Participant ID (e.g., 001)')
    parser.add_argument('--date', help='Date in YYYY-MM-DD format (default: today)')
    
    args = parser.parse_args()
    
    try:
        hr_data, date = get_heart_rate_data(args.participant, args.date)
        save_to_csv(args.participant, date, hr_data)
    except Exception as e:
        print(f"Error: {e}")
        raise

if __name__ == "__main__":
    main()