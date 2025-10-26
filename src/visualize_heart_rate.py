import argparse
from pathlib import Path
import csv
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def load_csv(filepath):
    """CSVファイルを読み込む"""
    timestamps = []
    heart_rates = []
    
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            timestamps.append(datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S'))
            heart_rates.append(int(row['heart_rate']))
    
    return timestamps, heart_rates

def plot_heart_rate(timestamps, heart_rates, title, output_path=None):
    """心拍数をプロット"""
    plt.figure(figsize=(12, 6))
    plt.plot(timestamps, heart_rates, linewidth=0.5, alpha=0.7)
    
    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel('Time')
    plt.ylabel('Heart Rate (bpm)')
    plt.grid(True, alpha=0.3)
    
    # x軸のフォーマット
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
    plt.gca().xaxis.set_major_locator(mdates.HourLocator(interval=2))
    plt.xticks(rotation=45)
    
    # 統計情報を表示
    avg_hr = sum(heart_rates) / len(heart_rates)
    max_hr = max(heart_rates)
    min_hr = min(heart_rates)
    
    stats_text = f'Avg: {avg_hr:.1f} bpm | Min: {min_hr} bpm | Max: {max_hr} bpm'
    plt.text(0.5, 0.95, stats_text, transform=plt.gca().transAxes,
             ha='center', va='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved plot: {output_path}")
    
    plt.show()

def find_latest_csv(participant_id, date_pattern=None):
    """最新のCSVファイルを検索"""
    output_dir = Path(__file__).parent / "output" / f"participant_{participant_id}"
    
    if not output_dir.exists():
        raise FileNotFoundError(f"Output directory not found: {output_dir}")
    
    csv_files = list(output_dir.glob("*_heartrate.csv"))
    
    if date_pattern:
        # 日付パターンでフィルタ
        csv_files = [f for f in csv_files if date_pattern in f.name]
    
    if not csv_files:
        raise FileNotFoundError(f"No CSV files found for participant {participant_id}")
    
    # 最新のファイルを返す
    return max(csv_files, key=lambda p: p.stat().st_mtime)

def main():
    parser = argparse.ArgumentParser(description='Visualize heart rate data')
    parser.add_argument('--participant', required=True, help='Participant ID (e.g., 001)')
    parser.add_argument('--date', help='Date pattern to search (e.g., 20250126)')
    parser.add_argument('--file', help='Specific CSV file path')
    parser.add_argument('--save', action='store_true', help='Save plot as PNG')
    
    args = parser.parse_args()
    
    try:
        # ファイルパス決定
        if args.file:
            csv_path = Path(args.file)
        else:
            csv_path = find_latest_csv(args.participant, args.date)
        
        print(f"Loading: {csv_path}")
        
        # データ読み込み
        timestamps, heart_rates = load_csv(csv_path)
        
        # タイトル生成
        date_str = timestamps[0].strftime('%Y-%m-%d')
        title = f"Heart Rate - Participant {args.participant} ({date_str})"
        
        # プロット
        output_path = None
        if args.save:
            output_path = csv_path.parent / f"{csv_path.stem}_plot.png"
        
        plot_heart_rate(timestamps, heart_rates, title, output_path)
        
    except Exception as e:
        print(f"Error: {e}")
        raise

if __name__ == "__main__":
    main()