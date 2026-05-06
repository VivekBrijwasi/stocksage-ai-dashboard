const data = {
  labels: [],
  datasets: [{
    label: "Price",
    data: []
  }]
};

const chart = new Chart(ctx, {
  type: "line",
  data: data
});

ws.onmessage = (event) => {
  const d = JSON.parse(event.data);

  data.labels.push(new Date().toLocaleTimeString());
  data.datasets[0].data.push(d.price);

  chart.update();
};