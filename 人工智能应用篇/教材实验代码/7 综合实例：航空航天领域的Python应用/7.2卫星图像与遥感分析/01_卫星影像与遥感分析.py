# 教材p254—260，真实公开同轨道替代影像；产品差异见说明。
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt
import rasterio
BASE=Path(__file__).resolve().parent
meta=json.loads((BASE/'素材来源.json').read_text(encoding='utf8'))
product=meta['product']
# 只加载替代产品实际存在的六个实际使用的反射波段，不虚构B8、B9、B11。
img={};profiles={}
for b in range(2,8):
    with rasterio.open(BASE/f'{product}_B{b}.TIF') as ds:
        raw=ds.read(1).astype(float)
        valid=ds.read(2)>0 if ds.count>1 else raw!=0
        # Collection2 Level2的比例与偏移来自该资产STAC元数据。
        key={1:'coastal',2:'blue',3:'green',4:'red',5:'nir08',6:'swir16',7:'swir22'}[b]
        info=meta['raster_bands'][key][0]
        img[f'b{b}']=np.where(valid,raw*info['scale']+info['offset'],np.nan)
        profiles[b]=ds.profile
        if b==4:
            row=min(1800,ds.height-1);col=min(1500,ds.width-1)
            print('产品：',product,'CRS：',ds.crs,'坐标变换：',ds.transform)
            print('原始DN尺寸：',raw.shape,'有效范围：',np.nanmin(raw[valid]),np.nanmax(raw[valid]))
            print('概览内取样位置：',row,col,'原始DN：',raw[row,col])
assert len({arr.shape for arr in img.values()})==1

def display_rgb(img,b_r,b_g,b_b,alpha=1.,figsize=(10,10)):
    rgb=np.stack([img[b_r],img[b_g],img[b_b]],axis=-1)
    rgb=rgb/np.nanmax(rgb)*alpha
    plt.figure(figsize=figsize)
    plt.imshow(np.clip(np.nan_to_num(rgb),0,1))
    plt.axis('off')

def normalized_difference(img,b1,b2):
    band1=img[b1];band2=img[b2]
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(np.abs(band1+band2)>1e-9,(band1-band2)/(band1+band2),np.nan)
display_rgb(img,'b4','b3','b2',alpha=2.);plt.savefig(BASE/'true_color.png')
display_rgb(img,'b7','b5','b3',alpha=2.);plt.savefig(BASE/'false_color.png')
ndvi=normalized_difference(img,'b5','b4')
# 原书称MNDWI却用了B3/B5，该组合实际为NDWI；保留原组合供对照，同时输出正确MNDWI。
ndwi_by_book=normalized_difference(img,'b3','b5')
mndwi=normalized_difference(img,'b3','b6')
fig,ax=plt.subplots(1,3,figsize=(15,5))
ax[0].imshow(ndvi,cmap='Greens',vmin=-1,vmax=1);ax[0].set_title('NDVI')
ax[1].imshow(ndwi_by_book,cmap='Blues',vmin=-1,vmax=1);ax[1].set_title('B3/B5 (book formula: NDWI)')
ax[2].imshow(mndwi,cmap='Blues',vmin=-1,vmax=1);ax[2].set_title('MNDWI B3/B6')
plt.savefig(BASE/'indices.png')
water_mask=np.isfinite(mndwi)&(mndwi>0)
plt.figure(figsize=(7,7));plt.imshow(water_mask);plt.savefig(BASE/'water_mask.png')
np.savez_compressed(BASE/'indices.npz',ndvi=ndvi,ndwi_by_book=ndwi_by_book,mndwi=mndwi,water_mask=water_mask)
print('有效NDVI像元：',np.isfinite(ndvi).sum(),'水体候选像元：',water_mask.sum())
assert np.isfinite(ndvi).any()
print('PASS：真实卫星TIF加载、元信息、真/假彩色、NDVI、原书水体公式对照与MNDWI全流程')
