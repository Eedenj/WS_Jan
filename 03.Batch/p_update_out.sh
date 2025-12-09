
#!/bin/bash
#Dit script kopieer 1x per dag de gehele Weerstation map naar Gdrive
#Als er een file b_update bestaat dan dordt de kopie actie eens per 3 minuten uitgevoerd
# dit is nog te bouwen
current_date_time=$(date)
echo "Script OUTPUT uitgevoerd op: $current_date_time" >>/home/pi/Weerstation/01.Logging/l_Gd_Output.log
rclone copy /home/pi/Weerstation/ Remote:WS_Jan/BCK-Weerstation/ >>/home/pi/Weerstation/01.Logging/l_BCK-Weerstation.log
