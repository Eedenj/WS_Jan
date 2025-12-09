#!/bin/bash

# Variabelen
gdrive_remote="Remote:"  # Pas dit aan met de naam van jouw rclone remote
remote_path="WS_Jan/RemExce-Push"
local_path="/home/pi/Weerstation/03.Batch"
script_name="p_remexecute.sh"

# Controleer of het bestand bestaat op de remote locatie
if rclone ls "${gdrive_remote}${remote_path}/${script_name}" | grep -q "${script_name}"; then
    echo "Bestand ${script_name} gevonden op de gdrive."

    # Kopieer het bestand naar de lokale map
    rclone copy "${gdrive_remote}${remote_path}/${script_name}" "${local_path}" && \
    echo "Bestand succesvol gekopieerd naar ${local_path}."

    # Maak het script uitvoerbaar
    chmod +x "${local_path}/${script_name}" && \
    echo "Uitvoerbaar gemaakt: ${local_path}/${script_name}."

    # Voer het script uit
    "${local_path}/${script_name}"
else
    echo "Bestand ${script_name} niet gevonden op de gdrive."
fi
echo "${gdrive_remote}${remote_path}/${script_name}"
