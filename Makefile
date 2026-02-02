make:
	echo "Exporting to web"
	echo ""
	pyxel package . main.py
	pyxel app2html noob-adventure.pyxapp
	mv noob-adventure.html index.html
	zip export.zip index.html noob-adventure.pyxapp
	echo ""
	echo "Export file generated! (export.zip)"
	echo ""
	echo "Upload export.zip to itch.io to publish it, or run pyxel play noob-adventure.pyxapp to play!"
