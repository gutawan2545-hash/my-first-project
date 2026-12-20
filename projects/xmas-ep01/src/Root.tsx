import React from 'react';
import {Composition, Still} from 'remotion';
import {Storyboard, SB_COUNT} from './compositions/Storyboard';
import {Animatic, AnimaticFrames, AF_COUNT, ANIMATIC_FRAMES} from './compositions/Animatic';
import {VIDEO} from './style/tokens';
import {RigW, RigM, RigA, RIG_W_COUNT, RIG_M_COUNT, RIG_A_COUNT} from './compositions/RigJobs';
import {StyleFrame} from './compositions/StyleFrame';
import {CharacterLineup} from './compositions/CharacterLineup';
import {LooksCast, LooksXY} from './compositions/Looks';
import {ExprFamily, ExprOthers, ExprXY} from './compositions/Expressions';
import {MouthsCast, MouthsXY} from './compositions/Mouths';
import {CostumeOut} from './compositions/Costumes';
import {PropsGifts, PropsGiftsScale, PropsBoxes, PropsBoxesScale, PropsFood, PropsFoodScale, PropsCarousel, PropsCarouselLayers, PropsDecor, PropsCarouselSpin} from './compositions/Props';
import {EnvBedroom, EnvBedroomCast, EnvLiving, EnvLivingCast, EnvToolshop, EnvToolshopCast, ExtrasSheet, EnvCosmetics, EnvCosmeticsCast, EnvDollshop, EnvDollshopCast, EnvClothes, EnvClothesCast, EnvDream, EnvDreamCast, EnvDreamBubble, EnvPark, EnvParkCast} from './compositions/Environments';

export const RemotionRoot: React.FC = () => (
  <>
    <Still id="StyleFrame" component={StyleFrame} width={VIDEO.width} height={VIDEO.height}
      defaultProps={{lineId: 'S01-L01'}} />
    <Still id="CharacterLineup" component={CharacterLineup} width={VIDEO.width} height={VIDEO.height} />
      <Still id="LooksXY" component={LooksXY} width={VIDEO.width} height={VIDEO.height} />
      <Still id="LooksCast" component={LooksCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="ExprXY" component={ExprXY} width={VIDEO.width} height={VIDEO.height} />
      <Still id="ExprFamily" component={ExprFamily} width={VIDEO.width} height={VIDEO.height} />
      <Still id="ExprOthers" component={ExprOthers} width={VIDEO.width} height={VIDEO.height} />
      <Still id="MouthsXY" component={MouthsXY} width={VIDEO.width} height={VIDEO.height} />
      <Still id="MouthsCast" component={MouthsCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="CostumeOut" component={CostumeOut} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvLiving" component={EnvLiving} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvLivingCast" component={EnvLivingCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvBedroom" component={EnvBedroom} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvBedroomCast" component={EnvBedroomCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvToolshop" component={EnvToolshop} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvToolshopCast" component={EnvToolshopCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="ExtrasSheet" component={ExtrasSheet} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvCosmetics" component={EnvCosmetics} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvCosmeticsCast" component={EnvCosmeticsCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvDollshop" component={EnvDollshop} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvDollshopCast" component={EnvDollshopCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvClothes" component={EnvClothes} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvClothesCast" component={EnvClothesCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvDream" component={EnvDream} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvDreamCast" component={EnvDreamCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvDreamBubble" component={EnvDreamBubble} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvPark" component={EnvPark} width={VIDEO.width} height={VIDEO.height} />
      <Still id="EnvParkCast" component={EnvParkCast} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsGifts" component={PropsGifts} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsGiftsScale" component={PropsGiftsScale} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsBoxes" component={PropsBoxes} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsBoxesScale" component={PropsBoxesScale} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsFood" component={PropsFood} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsFoodScale" component={PropsFoodScale} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsCarousel" component={PropsCarousel} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsCarouselLayers" component={PropsCarouselLayers} width={VIDEO.width} height={VIDEO.height} />
      <Still id="PropsDecor" component={PropsDecor} width={VIDEO.width} height={VIDEO.height} />
 <Composition id="AnimaticFrames" component={AnimaticFrames} width={VIDEO.width} height={VIDEO.height} fps={VIDEO.fps} durationInFrames={AF_COUNT} />
      <Composition id="Animatic" component={Animatic} width={VIDEO.width} height={VIDEO.height} fps={VIDEO.fps} durationInFrames={ANIMATIC_FRAMES} />
      <Composition id="Episode" component={Animatic} width={VIDEO.width} height={VIDEO.height} fps={VIDEO.fps} durationInFrames={ANIMATIC_FRAMES} defaultProps={{hud: false}} />
      <Composition id="RigW" component={RigW} width={1920} height={1080} fps={VIDEO.fps} durationInFrames={RIG_W_COUNT} />
      <Composition id="RigM" component={RigM} width={1920} height={1080} fps={VIDEO.fps} durationInFrames={RIG_M_COUNT} />
      <Composition id="RigA" component={RigA} width={2600} height={2620} fps={VIDEO.fps} durationInFrames={RIG_A_COUNT} />
      <Composition id="Storyboard1080" component={Storyboard} width={1920} height={1080} fps={VIDEO.fps} durationInFrames={SB_COUNT} />
      <Composition id="Storyboard" component={Storyboard} width={VIDEO.width} height={VIDEO.height} fps={VIDEO.fps} durationInFrames={SB_COUNT} />
      <Composition id="PropsCarouselSpin" component={PropsCarouselSpin} width={VIDEO.width} height={VIDEO.height} fps={VIDEO.fps} durationInFrames={135} />
    <Composition id="StyleFrameMotionTest" component={StyleFrame} width={VIDEO.width} height={VIDEO.height}
      fps={VIDEO.fps} durationInFrames={30} defaultProps={{lineId: 'S01-L03'}} />
  </>
);
