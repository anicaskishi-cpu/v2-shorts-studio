 let f=bg[b], cx=360,cy=515,H=716
 let side=sign
 if(codes[k[0]]){
   if(['walk','run'].includes(pose)){H=880;cy=515}
   else if(pose=='hold'){H=816;cy=511}
   else if(pose=='close'){H=933;cy=545;cx=360+side*133}
   else {H=880;cy=483;cx=360+('SMA'.includes(k[0])?-132:132)}
 }else{
   let comp={pack:[918,539],case:[580,734],packin:[900,536],bed:[626,645],save:[780,592],cash:[820,602],plates:[546,633],phone:[942,550],dial:[940,560],ringhand:[869,490],finger:[509,524],hands:[488,562],touch:[488,562],boss:[846,605],office:[857,511],father:[871,501],dad:[883,501],logo:[430,550],listen:[752,531],fall:[872,584],tin:[884,711],tinclose:[661,723],open:[702,627],sit:[920,633],file:[930,535],marriage:[943,538],letter:[936,543],receipt:[926,546],shake:[913,542],envelope:[936,549],question:[915,540],charm:[586,566],endcard:[670,559],mentor:[807,471],sec:[828,472],papag:[728,487],proposal:[762,470],family:[752,503],turn:[934,527],phonefall:[822,524],guards:[667,608],bow:[693,600],lineup:[615,615],salute:[676,595],meet:[702,588],number:[382,494],badge:[535,517],twin:[758,453],release:[848,493],meditate:[851,523],orbit:[840,501],sparkup:[814,534],breathe:[816,532],away:[822,532],leave:[841,484],writing:[815,527],hide:[859,532],reveal:[815,511]}
   if(comp[k])[H,cy]=comp[k]
   if(['drop','found','pickup'].includes(k)){H=k=='drop'?1050:615;cy=k=='drop'?514:k=='found'?734:765-595*p}
 }
 let tr=Math.min(.125,Math.hypot(dx,dy,dz)*.4)
 let zoom=720/H*(1+tr*.65+.025*p)
 let factor=1.085+tr*.67+(shot?.14:0)+(['view','carview','jewel','skyline','stop','motor'].includes(k)?.14*p:0)
 let bx=(640-640*factor)+side*(p-.5)*(factor-1)*620,by=(360-360*factor)+16*Math.tanh(dz)
 let ww=1280*factor,hh=ww*f.height/f.width
 if(k=='quake') bx+=10*sin(t*63)
 g.drawImage(f,bx,by+(720*factor-hh)*.5,ww,hh)
 if(room)rect(0,0,1280,720,b=='night'?'#09164265':'#240e3025')
 if(b=='work'||b=='estate')glow(1014,95,480,'#ffce854a')
 if(b=='shop')glow(160,87,300,'#ffc26247')
 at(640+20*Math.tanh(dx),360+13*Math.tanh(dz),zoom,.006*Math.tanh(dx));g.translate(-cx,-cy)
