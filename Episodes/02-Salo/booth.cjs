const fs=require('fs')
fs.writeFileSync('Voice-Booth.html',fs.readFileSync('booth.html','utf8').replace('__FILM__',fs.readFileSync('Preview.mp4').toString('base64')))
