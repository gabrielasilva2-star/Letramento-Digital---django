document.addEventListener("DOMContentLoaded", () => {

  const reveals = document.querySelectorAll(".reveal");

  function revealOnScroll(){
    const windowHeight = window.innerHeight;
    reveals.forEach(el => {
      const top = el.getBoundingClientRect().top;
      if(top < windowHeight - 120){
        el.classList.add("active");
      }
    });
  }

  window.addEventListener("scroll", revealOnScroll);
  revealOnScroll();

  const counters = document.querySelectorAll(".counter-number");

  counters.forEach(counter => {
    const target = +counter.getAttribute("data-target");
    let count = 0;
    const speed = 40;

    const updateCount = () => {
      const increment = target / speed;
      if(count < target){
        count += increment;
        counter.innerText = Math.ceil(count);
        setTimeout(updateCount, 40);
      } else {
        counter.innerText = target;
      }
    };

    updateCount();
  });

  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener("click", function(e){
      e.preventDefault();
      document.querySelector(this.getAttribute("href"))
        ?.scrollIntoView({ behavior: "smooth" });
    });
  });

});
