months = {'January', 'February', 'March', 'April', 'May', 'June'};
consumption = [320 280 350 400 450 500];

bar(consumption,'r')

set(gca, 'XTickLabel', months)
xlabel('Months')
ylabel('Electricity Consumption (kWh)')
title('Monthly Electricity Consumption')

legend('Electricity Consumption')
grid on