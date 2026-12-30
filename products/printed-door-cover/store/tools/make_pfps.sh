#!/bin/zsh
# 10 made-up male (26-35) Instagram profile pictures for the review story screenshots (Codex, free).
cd "${0:A:h}/../../../.."
D=products/printed-door-cover/assets/images/store/reviews/pfp
mkdir -p $D
B="Square 1:1 Instagram profile picture, real candid iPhone photo, NOT a studio portrait, NOT AI-looking: natural skin texture, pores, slight phone noise, ordinary light, face clearly visible and centered so it works in a small circle crop. No text, no watermark, no logos, no crests."
typeset -A P
P[jake]="British man, 27, short faded haircut, light stubble, grey hoodie, selfie in a car (driver seat), daylight through the window, slight smile. $B"
P[marc]="Spanish man, 33, dark hair, trimmed beard, white t-shirt, photo taken by a friend on a beach at sunset, squinting smile, sea behind him. $B"
P[adri]="Spanish man, 26, curly dark hair, clean shave, black t-shirt, gym mirror selfie cropped to head and shoulders, phone partly visible. $B"
P[dan]="British man, 35, short brown hair, full beard, navy quarter-zip jumper, smiling selfie outdoors in a park on an overcast day. $B"
P[sam]="Black British man, 29, short twists, small moustache, plain red t-shirt, selfie in a pub with a pint glass slightly visible, warm indoor light. $B"
P[ryan]="Irish man, 31, ginger short hair and beard, dark green jacket, selfie on a windy hill, hair a bit messy, big grin. $B"
P[tom]="White man, 34, buzz cut, light stubble, holding a golden retriever's head next to his face, both looking at the camera, living room. $B"
P[lukas]="German man, 30, blond undercut, clean shave, plain black t-shirt, photo in a beer garden, sunglasses pushed up on his head, laughing. $B"
P[karim]="French-Algerian man, 28, short black hair with fade, neat beard, cream knit sweater, night city photo with street lights blurred behind, calm look. $B"
P[mike]="American man, 32, brown hair under a backwards plain cap, short beard, plain grey tee, selfie on a couch with a TV glow, relaxed smile. $B"
for k in ${(k)P}; do
  [[ -f $D/pfp-$k.png ]] && continue
  tools/codex-image.sh $D/pfp-$k.png "${P[$k]}" > /dev/null 2>&1 &
done
wait
ls $D/*.png
