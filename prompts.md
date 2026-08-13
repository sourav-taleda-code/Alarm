# AI Prompts Used for CLI Task Management System

Here is a record of the prompts used to generate the CLI Task Management System and Background Daemon:

1. `import argsparse. json . os, time, datetime,ZoneInfo, Define a constant Db_File  it should point to tasks.json Donot include comment in this`
2. `Write a function init_db() that check DB_File if this doesnot exist create and initialize with empton Json array . Donot include comments`
3. `Write a function named add_task(task, deadline, time) init_db() reads the task.json append that task with taskname , deadline  timezone and empty alert sent write backs to the tasks json file and should a success message`
4. `function run_clock(timezone ) ZOneInfo infinite.sleep  so that it can clear the terminal and print the time in HH:MM:SS Should handle the keyboard when we type ctrl c it should exit`
5. `create main parse arguments with subcommands add and clock`
6. `positional arguments to add subparser (task , deadline , timezone`
7. `main function to add a tak route_clock structure shiould follow this`
8. `parse these in the main() route the add command to add_task() route_clock() and the blcok`
9. `write a function trigger_the alert(task, intervals) print \a and ouputs the message stating which task is due in how many minutes Do not include comments in the code`
10. `import json , time , os , datetime and ZoneInfo define the DB_File to taks.json and intervals [120,60,30]`
11. `create run_demo it should check the loop if the Db file exist or not and safely load the JSON and it fails or is missing sleep 10`
12. `Inside the loop to fetch the current UTC time , For each task  , parse its deadline into a timezone-aware and the datetime check it falls in the interbal and alert is sent , please trigger the alert and update the alerts_sent .`
13. `if any alerts were recorded write the the updated task list back to the DB _Fle add a time.sleep(10) and at the end of the loop include the main entry point`
14. `what are edge cases are coveredfor daemen`
15. `update the readme according as how the file works and also create a architecture diagram of the code`
16. `add a seperate file for prompts used`
