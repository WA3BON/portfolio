document.addEventListener('DOMContentLoaded', function () {

  /* ===============================
     Splide カルーセル
  =============================== */
  const productCarousel = document.querySelector('#carousel');

  if (productCarousel && window.Splide) {
    const splide = new Splide('#carousel', {
      type: 'loop',
      perPage: 3,
      perMove: 1,
      gap: '1rem',
      arrows: true,
      pagination: false,
      focus: 'center',
      breakpoints: {
        767: { perPage: 1 },
      },
    });

    function updateCenterClass() {
      const slides = document.querySelectorAll('#carousel .splide__slide');

      slides.forEach(slide =>
        slide.classList.remove('is-center')
      );

      const centerSlide = slides[splide.index];
      if (centerSlide) {
        centerSlide.classList.add('is-center');
      }
    }

    splide.on('mounted move', updateCenterClass);
    splide.mount();
  }

  /* ===============================
     フェードイン（Intersection Observer）
  =============================== */
  document.querySelectorAll('.fade-in').forEach((el) => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        el.classList.remove('opacity-0', 'translate-y-6');
        el.classList.add('opacity-100', 'translate-y-0');
        observer.unobserve(el);
      }
    }, { threshold: 0.4 });

    observer.observe(el);
  });

    /* ===============================
     入力フォームの装飾
  =============================== */
  const inputs = document.querySelectorAll('input, select, textarea');
  inputs.forEach(input => {
    input.classList.add(
      'w-full', 'px-4', 'py-2', 'border', 'border-[#9e7b3b]',
      'rounded-lg', 'focus:outline-none', 'focus:ring-2', 'focus:ring-[#9e7b3b]'
    );
    if (input.tagName === 'TEXTAREA') {
      input.classList.add('h-32', 'resize-none');
    }
  });

  /* ===============================
     Parallax（Alpine.js 用）
  =============================== */
  window.parallax = function () {
    return {
      scrollY: 0,
      bgY: 0,
      leafY: 0,
      init() {
        window.addEventListener('scroll', () => this.handleScroll());
        this.handleScroll();
      },
      handleScroll() {
        this.scrollY = window.scrollY;
        this.bgY = this.scrollY * 0.3;
        this.leafY = this.scrollY * 0.6;
      }
    };
  };

});

document.addEventListener('alpine:init', () => {
  Alpine.data('typingEffect', (text) => ({
    text,
    display: '',
    index: 0,
    timer: null,

    start() {
      if (!this.text) return

      this.timer = setInterval(() => {
        this.display += this.text[this.index]
        this.index++

        if (this.index >= this.text.length) {
          clearInterval(this.timer)
        }
      }, 120)
    }
  }))
})

document.addEventListener('alpine:init', () => {
  Alpine.data('typingLoop', (text) => ({
    text,
    display: '',
    index: 0,
    isDeleting: false,
    speed: 120,
    wait: 1000,

    start() {
      if (!this.text) return

      setInterval(() => {
        if (!this.isDeleting) {
          this.display = this.text.slice(0, this.index + 1)
          this.index++

          if (this.index === this.text.length) {
            setTimeout(() => {
              this.isDeleting = true
            }, this.wait)
          }
        } else {
          this.display = this.text.slice(0, this.index - 1)
          this.index--

          if (this.index === 0) {
            this.isDeleting = false
          }
        }
      }, this.speed)
    }
  }))
})