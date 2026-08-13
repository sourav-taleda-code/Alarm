import json
import time
import os
import datetime
from zoneinfo import ZoneInfo

DB_File = "tasks.json"
intervals = [120, 60, 30]

def trigger_the_alert(task, intervals):
    print(f"\aTask '{task}' is due in {intervals} minutes.")

def run_demo():
    while True:
        if not os.path.exists(DB_File):
            time.sleep(10)
            continue
            
        try:
            with open(DB_File, 'r') as f:
                tasks = json.load(f)
        except Exception:
            time.sleep(10)
            continue
        now_utc = datetime.datetime.now(datetime.timezone.utc)
        updated = False
        
        for task_obj in tasks:
            deadline_str = task_obj.get("deadline", "")
            tz_str = task_obj.get("timezone", "UTC")
            if not tz_str:
                tz_str = "UTC"
            
            try:
                tz = ZoneInfo(tz_str)
            except Exception:
                continue
                
            try:
                if ":" in deadline_str and "-" not in deadline_str:
                    dt = datetime.datetime.now(tz)
                    time_obj = datetime.datetime.strptime(deadline_str, "%H:%M").time()
                    task_dt = datetime.datetime.combine(dt.date(), time_obj, tzinfo=tz)
                else:
                    task_dt = datetime.datetime.strptime(deadline_str, "%Y-%m-%d %H:%M").replace(tzinfo=tz)
            except ValueError:
                continue
                
            diff = task_dt - now_utc
            minutes_left = int(diff.total_seconds() // 60)
            
            for interval in sorted(intervals):
                if 0 <= minutes_left <= interval:
                    sent = str(task_obj.get("alert_sent", ""))
                    sent_list = sent.split(',') if sent else []
                    if str(interval) not in sent_list:
                        trigger_the_alert(task_obj["taskname"], interval)
                        sent_list.append(str(interval))
                        task_obj["alert_sent"] = ",".join(sent_list)
                        updated = True
                    break
                    
        if updated:
            with open(DB_File, 'w') as f:
                json.dump(tasks, f, indent=4)
                
        time.sleep(10)

if __name__ == "__main__":
    run_demo()
