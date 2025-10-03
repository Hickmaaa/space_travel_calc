import matplotlib.pyplot as plt

acceleration_gforce = 1

# TODO:  replace distance1, distance2, ..., distance5 with 5 distances (in light years) of your choice
distances_in_light_years = [1, 10, 100, 500, 1000]

#TODO:  replace n_time1, n_time2, ..., n_time5 with the corresponding newtonian physics travel times
newtonian_time = [1.39, 4.4, 13.93, 31.15, 44.05]

#TODO:  replace rt_time1, rt_time2, ..., rt_time5 with the corresponding relativistic physics traveler times
relativistic_traveler_time = [1.29, 3.02, 5.18, 6.73, 7.40]

#TODO:  replace ro_time1, ro_time2, ..., ro_time5 with the corresponding relativistic physics observer times
relativistic_observer_time = [1.71, 10.93, 100.97, 500.97, 1000.97]

#plt.plot(distances_in_light_years, newtonian_time, 'co', size=2, label='Newtonian')
#plt.plot(distances_in_light_years, relativistic_traveler_time, 'mo', size=2, label='Relativistic (Traveler)')
#plt.plot(distances_in_light_years, relativistic_observer_time, 'bo', size=2, label='Relativistic (Observer)')
# NOTE: If the above three lines are causing an error about keyword args, comment them out and uncomment (delete the #) the following three lines: 
plt.plot(distances_in_light_years, newtonian_time, 'co', label='Newtonian')
plt.plot(distances_in_light_years, relativistic_traveler_time, 'mo', label='Relativistic (Traveler)')
plt.plot(distances_in_light_years, relativistic_observer_time, 'bo', label='Relativistic (Observer)')
plt.xlabel('Distance (light years)')
plt.ylabel('Time (years)')
plt.title(f'Space Travel Time Comparison with {acceleration_gforce}g Acceleration')
plt.legend(loc=0)
plt.show()
