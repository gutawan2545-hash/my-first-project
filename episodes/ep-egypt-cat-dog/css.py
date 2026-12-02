ANIM_CSS = '''
svg .spin,svg .spinR,svg .breathe,svg .blink,svg .flick,svg .fall,svg .sway,svg .drift,svg .twinkle,svg .aw,svg .smoke,svg .flame,svg .belt,svg .flutter,svg .steam,svg .writeHand,svg .hammerArm,svg .bob{transform-box:fill-box}
.spin{animation:spin 8s linear infinite;transform-origin:50% 50%}
.spinR{animation:spin 8s linear infinite reverse;transform-origin:50% 50%}
@keyframes spin{to{transform:rotate(360deg)}}
.breathe{animation:breathe 3.6s ease-in-out infinite;transform-origin:50% 100%}
@keyframes breathe{0%,100%{transform:scale(1,1)}50%{transform:scale(1.008,1.018)}}
.blink{opacity:0;animation:blink 4.3s infinite}
@keyframes blink{0%,93%{opacity:0}94%,97%{opacity:1}98%,100%{opacity:0}}
.flick{animation:flick 2.3s infinite;transform-origin:50% 50%}
@keyframes flick{0%{opacity:.9}17%{opacity:1}31%{opacity:.82}46%{opacity:.97}62%{opacity:.86}80%{opacity:1}100%{opacity:.9}}
.flame{animation:flame .9s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes flame{0%{transform:scale(1,1) skewX(0)}50%{transform:scale(.94,1.08) skewX(3deg)}100%{transform:scale(1.04,.94) skewX(-3deg)}}
.fall{animation:fall 9s linear infinite}
@keyframes fall{from{transform:translateY(0)}to{transform:translateY(var(--h,960px))}}
.sway{animation:sway 6s ease-in-out infinite alternate}
@keyframes sway{from{transform:translateX(-8px)}to{transform:translateX(8px)}}
.drift{animation:drift 7s ease-in-out infinite alternate}
.drift.d1{animation-duration:9s;animation-delay:-3s}.drift.d2{animation-duration:11s;animation-delay:-5s}
@keyframes drift{from{transform:translate(-4px,4px)}to{transform:translate(5px,-9px)}}
.twinkle{animation:tw 3s ease-in-out infinite alternate}.twinkle.t1{animation-duration:4.2s}.twinkle.t2{animation-duration:2.4s;animation-delay:-1s}
@keyframes tw{from{opacity:.55}to{opacity:1}}
.aw{animation:aw 9s ease-in-out infinite alternate;transform-origin:50% 50%}
.aw.a2{animation-duration:12s;animation-delay:-4s}.aw.a3{animation-duration:15s;animation-delay:-7s}
@keyframes aw{0%{transform:translateX(-14px) scaleY(.92);opacity:.75}50%{opacity:1}100%{transform:translateX(16px) scaleY(1.08);opacity:.85}}
.smoke{animation:smoke 5s linear infinite;transform-origin:50% 100%}
@keyframes smoke{0%{transform:translate(0,0) scale(.6);opacity:0}15%{opacity:.55}100%{transform:translate(14px,-70px) scale(1.6);opacity:0}}
.steam{animation:steam 3.2s ease-out infinite;transform-origin:0 50%}
@keyframes steam{0%{transform:translate(0,0) scale(.4);opacity:0}20%{opacity:.6}100%{transform:translate(26px,-14px) scale(1.5);opacity:0}}
.belt{animation:belt 6s linear infinite}
@keyframes belt{from{transform:translateX(0)}to{transform:translateX(var(--bw,200px))}}
.flutter{animation:flutter 1.7s ease-in-out infinite alternate;transform-origin:50% 0}
@keyframes flutter{from{transform:rotate(-4deg) skewY(-2deg)}to{transform:rotate(5deg) skewY(2deg)}}
.writeHand{animation:write .5s ease-in-out infinite alternate}
@keyframes write{from{transform:translate(0,0)}to{transform:translate(3px,1.5px)}}
.hammerArm{animation:ham .7s ease-in-out infinite alternate;transform-origin:20% 20%}
@keyframes ham{from{transform:rotate(0)}to{transform:rotate(26deg)}}
.bob{animation:bob 2.6s ease-in-out infinite alternate}
@keyframes bob{from{transform:translateY(0)}to{transform:translateY(-4px)}}
.paused *{animation-play-state:paused!important}
'''
