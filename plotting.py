import numpy as np
import matplotlib.pyplot as plt
from models import *

def plot_rate ( rate , Rh=50 , color=None , label=None ) :
    T = len(rate)
    times_ms = np.arange( T ) * ( 1000 / T )

    if ( label == None ) and ( color == None ) :
        plt.plot( times_ms , rate )
    elif label == None :
        plt.plot( times_ms , rate , color=color )
    elif color == None :
        plt.plot( times_ms , rate , label=label )
    else :
        plt.plot( times_ms , rate , color=color , label=label )


def plot_spike_rasters( model , spikes , rates , jumps=None , Rh=50 ) :
    #set-up plot, get colour list for plots
    cmap = plt.get_cmap('tab10')
    trial_colors = [cmap(i) for i in range(len(spikes))]
    fig, (ax1, ax2, ax3) = plt.subplots(nrows=3, ncols=1, figsize=(10, 8), sharex=True)

    #create time list to plot against (in ms)
    T = len(spikes[0])
    times = np.linspace(0, T, num=T)
    times = (times/T) * 1000

    #plot rates on the top sub-plot
    for i in range(len(rates)):
        ax1.plot(times, rates[i], alpha=0.5, color=trial_colors[i])
    
    ax2.set_xlabel('Time (ms)')
    ax1.set_ylabel('Rate (sp/s)')
    ax1.set_title('Spike Rates')
    ax1.grid(True, linestyle='--', alpha=0.5)

    #plot rasters on the middle sub-plot
    spike_times = []                                        #plt.eventplot takes event indexes
    for spike_train in spikes:
        spike_times.append(np.flatnonzero(spike_train))
    for i in range(len(spike_times)):
        spike_times[i] = spike_times[i]*(1000/T)
    ax2.eventplot(spike_times, colors=trial_colors, lineoffsets=1, linelengths=0.5)

    #for step model plot jump times and histogram of jump times
    if model=='step':
        trial_indices = []
        jumps_ms = []
        for i in range(len(jumps)):
            if jumps[i] < T:
                trial_indices.append(i)
                jumps_ms.append(jumps[i] * 1000/T)
        jumps_ms = np.array(jumps_ms)
        #trial_indices = [i for i in range(len(spikes))]
        #jumps_ms = (jumps/T)*1000
        ax2.scatter(jumps_ms, trial_indices, color='red', marker='o', s=40, zorder=3)  
        counts, edges = np.histogram(jumps_ms, 10)
        bin_widths = np.diff(edges)
        bin_mids = edges[:-1] + bin_widths/2
        ax3.bar(bin_mids, counts, width=bin_widths, alpha=0.7)
        ax3.set_ylabel('Count')
        ax3.set_title('Jump Time Histogram')
        ax3.grid(True, axis='x', linestyle='--', alpha=0.7)

    #for ramp model plot saturation times and histogram of saturation times
    if model=='ramp':
        trial_indices = []
        Rh_times = []
        for i in range(len(rates)):
            indices = np.where(rates[i]>=Rh)[0]
            if indices.size>0:
                Rh_times.append(indices[0])
                trial_indices.append(i)
        Rh_times = np.array(Rh_times)
        Rh_times_ms = (Rh_times/T)*1000
        ax2.scatter(Rh_times_ms, trial_indices, color='red', marker='o', s=40, zorder=3)  
        counts, edges = np.histogram(Rh_times_ms, 10)
        bin_widths = np.diff(edges)
        bin_mids = edges[:-1] + bin_widths/2
        ax3.bar(bin_mids, counts, width=bin_widths, alpha=0.7)
        ax3.set_ylabel('Count')
        ax3.set_title('Histogram of times at which rate reaches Rh')
        ax3.grid(True, axis='x', linestyle='--', alpha=0.7)

    ax2.set_ylabel('Trial Number')
    ax2.set_title('Spike Raster Plot')
    ax2.grid(True, axis='x', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()


def plot_jumps_hist ( jumps , T=100 ) :
    jumps_ms = jumps * 1000/T
    counts, edges = np.histogram(jumps_ms, 10)
    bin_widths = np.diff(edges)
    bin_mids = edges[:-1] + bin_widths/2
    plt.bar(bin_mids, counts, width=bin_widths, alpha=0.7)
    plt.title('Jump Time Histogram')
    plt.grid(True, axis='x', linestyle='--', alpha=0.7)