%Parametri orbitali
T_orb = 5400; 
t_sun = 3600;

%parametri termici 1-nodo (1U/3U)
C_th = 150; %capacità termica equivalente
Q_sun = 4.5; % componente solare
Q_int = 2.0; % dissipazione interna media
eps_A = 0.85 * 0.06; % emissività * area radiante
sigma = 5.670374419e-8; % costante di boltzmann
T_init = 283.15; % temperatura iniziale 10 gradi °C
%[output:3f8bdc30]
%[output:5f42ff5c]

%[appendix]{"version":"1.0"}
%---
%[metadata:view]
%   data: {"layout":"onright","rightPanelPercent":22.2}
%---
%[output:3f8bdc30]
%   data: {"dataType":"text","outputData":{"text":"  Name        Size            Bytes  Class                        Attributes\n\n  C_th        1x1                 8  double                                 \n  Q_int       1x1                 8  double                                 \n  Q_sun       1x1                 8  double                                 \n  T_init      1x1                 8  double                                 \n  T_orb       1x1                 8  double                                 \n  eps_A       1x1                 8  double                                 \n  out         1x1              6937  Simulink.SimulationOutput              \n  sigma       1x1                 8  double                                 \n  t_sun       1x1                 8  double                                 \n\n","truncated":false}}
%---
%[output:5f42ff5c]
%   data: {"dataType":"error","outputData":{"errorType":"runtime","text":"Unable to resolve the name 'T_degC.Time'."}}
%---
