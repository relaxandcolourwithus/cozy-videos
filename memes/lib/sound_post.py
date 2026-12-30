duck=1-.45*np.clip(np.convolve(np.abs(vo),np.ones(6000)/6000,'same')/.06,0,1)
m=vo+fx*.8+mu*duck*.8
m=np.tanh(m*1.25); m=m/np.abs(m).max()*.93
f=int(.35*SR); m[-f:]*=np.linspace(1,0,f)
sf.write(EP+'/mix.wav',np.stack([m,m],1),SR); print(END,[(k,round(S[k]+D[k],2)) for k in S])
