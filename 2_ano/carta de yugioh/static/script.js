const snowflakes = [];
const snowflakeCount = 100;

for (let i = 0; i < snowflakeCount; i++) {
  const snowflake = document.createElement('div');
  snowflake.classList.add('snowflake');
  snowflake.style.left = `${Math.random() * window.innerWidth}px`;
  snowflake.style.top = `${Math.random() * window.innerHeight}px`;
  snowflake.style.animationDuration = `${Math.random() * 6 + 2}s`;
  snowflake.style.animationDelay = `${Math.random() * 2}s`;
  document.body.appendChild(snowflake);
  snowflakes.push(snowflake);
}

function animateSnowflakes() {
  for (const snowflake of snowflakes) {
    const top = parseInt(snowflake.style.top);
    snowflake.style.top = `${top + 1}px`;
    if (top > window.innerHeight) {
      snowflake.style.top = `${-100}px`;
      snowflake.style.left = `${Math.random() * window.innerWidth}px`;
    }
  }
  requestAnimationFrame(animateSnowflakes);
}

requestAnimationFrame(animateSnowflakes);