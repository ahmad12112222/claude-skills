V="curves=all='0/0 0.25/0.165 0.5/0.415 0.75/0.70 1/0.985',colorbalance=bs=.03:bm=.05:bh=.07:rm=-.01,eq=saturation=0.86"
ffmpeg -v error -y -i v_c3_flat.mp4 -vf "$V" -c:v libx264 -preset veryfast -crf 16 -threads 3 -pix_fmt yuv420p v_c3g.mp4; echo GRADED2
