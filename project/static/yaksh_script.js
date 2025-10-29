class yaksh116 {
    constructor() {
        this.yaksh117();
        this.yaksh118();
    }

    yaksh117() {
        this.yaksh119();
        this.yaksh120();
        this.yaksh121();
        this.yaksh122();
    }

    yaksh118() {
        console.log('Yaksh Heritage System Initialized');
    }

    yaksh119() {
        const yaksh123 = document.querySelectorAll('.yaksh81 input, .yaksh81 select');
        yaksh123.forEach(yaksh124 => {
            yaksh124.addEventListener('focus', this.yaksh125);
            yaksh124.addEventListener('blur', this.yaksh126);
        });
    }

    yaksh125(yaksh127) {
        const yaksh128 = yaksh127.target;
        yaksh128.parentElement.classList.add('yaksh129');
    }

    yaksh126(yaksh127) {
        const yaksh128 = yaksh127.target;
        if (!yaksh128.value) {
            yaksh128.parentElement.classList.remove('yaksh129');
        }
    }

    yaksh120() {
        const yaksh130 = document.querySelectorAll('.yaksh77, .yaksh78');
        yaksh130.forEach(yaksh131 => {
            yaksh131.addEventListener('mouseenter', this.yaksh132);
            yaksh131.addEventListener('mouseleave', this.yaksh133);
            yaksh131.addEventListener('click', this.yaksh134);
        });
    }

    yaksh132(yaksh127) {
        yaksh127.target.style.transform = 'translateY(-2px)';
        yaksh127.target.style.boxShadow = '0 5px 15px rgba(102, 126, 234, 0.4)';
    }

    yaksh133(yaksh127) {
        yaksh127.target.style.transform = 'translateY(0)';
        yaksh127.target.style.boxShadow = 'none';
    }

    yaksh134(yaksh127) {
        yaksh127.target.style.transform = 'scale(0.95)';
        setTimeout(() => {
            yaksh127.target.style.transform = 'scale(1)';
        }, 150);
    }

    yaksh121() {
        const yaksh135 = document.querySelectorAll('form');
        yaksh135.forEach(yaksh136 => {
            yaksh136.addEventListener('submit', this.yaksh137);
        });
    }

    yaksh137(yaksh127) {
        const yaksh136 = yaksh127.target;
        const yaksh138 = yaksh136.querySelector('button[type="submit"]');

        if (yaksh138) {
            yaksh138.disabled = true;
            yaksh138.innerHTML = 'Processing...';

            setTimeout(() => {
                yaksh138.disabled = false;
                yaksh138.innerHTML = 'Submit';
            }, 2000);
        }
    }

    yaksh122() {
        const yaksh139 = document.querySelectorAll('.yaksh12');
        yaksh139.forEach(yaksh140 => {
            yaksh140.addEventListener('change', this.yaksh141);
        });
    }

    yaksh141(yaksh127) {
        const yaksh140 = yaksh127.target;
        const yaksh142 = yaksh140.files[0];

        if (yaksh142) {
            const yaksh143 = this.yaksh144(yaksh142.size);
            const yaksh145 = this.yaksh146(yaksh142.type);

            if (!yaksh145) {
                this.yaksh147('Please select a valid image file (PNG, JPG, JPEG, GIF)');
                yaksh140.value = '';
                return;
            }

            if (yaksh143 > 5) {
                this.yaksh147('File size should be less than 5MB');
                yaksh140.value = '';
                return;
            }

            this.yaksh148(yaksh142);
        }
    }

    yaksh144(yaksh149) {
        return yaksh149 / (1024 * 1024);
    }

    yaksh146(yaksh150) {
        const yaksh151 = ['image/png', 'image/jpeg', 'image/jpg', 'image/gif'];
        return yaksh151.includes(yaksh150);
    }

    yaksh147(yaksh105) {
        const yaksh152 = document.createElement('div');
        yaksh152.className = 'yaksh153';
        yaksh152.innerHTML = `
            <div class="yaksh154">
                <span class="yaksh155">⚠</span>
                <span>${yaksh105}</span>
                <button class="yaksh156" onclick="this.parentElement.remove()">×</button>
            </div>
        `;

        document.body.appendChild(yaksh152);

        setTimeout(() => {
            if (yaksh152.parentElement) {
                yaksh152.remove();
            }
        }, 5000);
    }

    yaksh148(yaksh142) {
        const yaksh157 = new FileReader();

        yaksh157.onload = function(yaksh127) {
            const yaksh158 = document.createElement('div');
            yaksh158.className = 'yaksh159';
            yaksh158.innerHTML = `
                <img src="${yaksh127.target.result}" alt="Preview" class="yaksh160">
                <div class="yaksh161">Image Preview</div>
            `;

            const yaksh162 = document.querySelector('.yaksh81 input[type="file"]').parentElement;
            const yaksh163 = yaksh162.querySelector('.yaksh159');

            if (yaksh163) {
                yaksh163.remove();
            }

            yaksh162.appendChild(yaksh158);
        };

        yaksh157.readAsDataURL(yaksh142);
    }
}

class yaksh164 {
    constructor() {
        this.yaksh165 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
        this.yaksh166 = 8;
    }

    yaksh167() {
        let yaksh168 = '';
        for (let yaksh169 = 0; yaksh169 < this.yaksh166; yaksh169++) {
            yaksh168 += this.yaksh165.charAt(Math.floor(Math.random() * this.yaksh165.length));
        }
        return yaksh168;
    }

    yaksh170(yaksh171) {
        return yaksh171.replace(/[^A-Z0-9]/g, '').toUpperCase();
    }

    yaksh172(yaksh171) {
        const yaksh173 = /^[A-Z0-9]{8}$/;
        return yaksh173.test(yaksh171);
    }
}

class yaksh174 {
    constructor() {
        this.yaksh175 = [];
        this.yaksh176();
    }

    yaksh176() {
        this.yaksh177();
        this.yaksh178();
    }

    yaksh177() {
        const yaksh179 = document.getElementById('yaksh180');
        if (yaksh179) {
            yaksh179.addEventListener('input', this.yaksh181.bind(this));
        }
    }

    yaksh181(yaksh127) {
        const yaksh182 = yaksh127.target.value.toUpperCase();
        const yaksh183 = new yaksh164();
        const yaksh184 = yaksh183.yaksh170(yaksh182);

        yaksh127.target.value = yaksh184;

        if (yaksh184.length === 8) {
            this.yaksh185(yaksh184);
        }
    }

    yaksh185(yaksh171) {
        console.log('Searching for ID:', yaksh171);
    }

    yaksh178() {
        const yaksh186 = document.querySelectorAll('.yaksh99');
        yaksh186.forEach((yaksh187, yaksh169) => {
            yaksh187.style.animationDelay = `${yaksh169 * 0.1}s`;
            yaksh187.classList.add('yaksh188');
        });
    }
}

class yaksh189 {
    constructor() {
        this.yaksh190 = false;
        this.yaksh191();
    }

    yaksh191() {
        this.yaksh192();
        this.yaksh193();
    }

    yaksh192() {
        const yaksh194 = document.querySelector('.yaksh68');
        let yaksh195 = window.scrollY;

        window.addEventListener('scroll', () => {
            const yaksh196 = window.scrollY;

            if (yaksh196 > yaksh195 && yaksh196 > 100) {
                yaksh194.style.transform = 'translateY(-100%)';
            } else {
                yaksh194.style.transform = 'translateY(0)';
            }

            yaksh195 = yaksh196;
        });
    }

    yaksh193() {
        const yaksh197 = document.querySelectorAll('a[href^="#"]');
        yaksh197.forEach(yaksh198 => {
            yaksh198.addEventListener('click', this.yaksh199);
        });
    }

    yaksh199(yaksh127) {
        yaksh127.preventDefault();

        const yaksh200 = yaksh127.target.getAttribute('href');
        if (yaksh200 === '#') return;

        const yaksh201 = document.querySelector(yaksh200);
        if (yaksh201) {
            yaksh201.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    }
}

class yaksh202 {
    constructor() {
        this.yaksh203 = new yaksh164();
        this.yaksh204();
    }

    yaksh204() {
        this.yaksh205();
        this.yaksh206();
    }

    yaksh205() {
        const yaksh207 = document.getElementById('yaksh208');
        if (yaksh207) {
            yaksh207.addEventListener('click', this.yaksh209.bind(this));
        }
    }

    yaksh209() {
        const yaksh210 = this.yaksh203.yaksh167();
        this.yaksh211(`Generated ID: ${yaksh210}`, 'success');
    }

    yaksh206() {
        const yaksh212 = document.querySelectorAll('.yaksh103');
        yaksh212.forEach(yaksh213 => {
            const yaksh214 = yaksh213.textContent.toLowerCase();
            yaksh213.style.color = yaksh214 === 'ascendant' ? '#28a745' : '#dc3545';
        });
    }

    yaksh211(yaksh105, yaksh215) {
        const yaksh152 = document.createElement('div');
        yaksh152.className = `yaksh216 yaksh217`;
        yaksh152.innerHTML = `
            <div class="yaksh218">
                <span class="yaksh219">${this.yaksh220(yaksh215)}</span>
                <span>${yaksh105}</span>
                <button class="yaksh221" onclick="this.parentElement.parentElement.remove()">×</button>
            </div>
        `;

        document.body.appendChild(yaksh152);

        setTimeout(() => {
            if (yaksh152.parentElement) {
                yaksh152.remove();
            }
        }, 3000);
    }

    yaksh220(yaksh215) {
        const yaksh222 = {
            'success': '✅',
            'error': '❌',
            'warning': '⚠️',
            'info': 'ℹ️'
        };
        return yaksh222[yaksh215] || 'ℹ️';
    }
}

class yaksh223 {
    constructor() {
        this.yaksh224 = [];
        this.yaksh225();
    }

    yaksh225() {
        this.yaksh226();
        this.yaksh227();
    }

    yaksh226() {
        const yaksh228 = document.querySelector('.yaksh98');
        if (yaksh228) {
            this.yaksh229(yaksh228);
        }
    }

    yaksh229(yaksh228) {
        const yaksh230 = new IntersectionObserver((yaksh231) => {
            yaksh231.forEach((yaksh232) => {
                if (yaksh232.isIntersecting) {
                    yaksh232.target.classList.add('yaksh233');
                }
            });
        }, {
            threshold: 0.1
        });

        const yaksh234 = yaksh228.querySelectorAll('.yaksh99');
        yaksh234.forEach(yaksh235 => {
            yaksh230.observe(yaksh235);
        });
    }

    yaksh227() {
        const yaksh236 = document.querySelectorAll('.yaksh87');
        yaksh236.forEach(yaksh237 => {
            yaksh237.addEventListener('mouseenter', this.yaksh238);
            yaksh237.addEventListener('mouseleave', this.yaksh239);
        });
    }

    yaksh238(yaksh127) {
        yaksh127.target.style.transform = 'scale(1.02)';
        yaksh127.target.style.transition = 'transform 0.3s ease';
    }

    yaksh239(yaksh127) {
        yaksh127.target.style.transform = 'scale(1)';
    }
}

document.addEventListener('DOMContentLoaded', function() {
    window.yaksh240 = new yaksh116();
    window.yaksh241 = new yaksh174();
    window.yaksh242 = new yaksh189();
    window.yaksh243 = new yaksh202();
    window.yaksh244 = new yaksh223();
});

function yaksh245(yaksh171) {
    const yaksh183 = new yaksh164();
    if (yaksh183.yaksh172(yaksh171)) {
        window.location.href = `/search?q=${yaksh171}`;
    } else {
        window.yaksh243.yaksh211('Please enter a valid 8-character ID', 'error');
    }
}

function yaksh246(yaksh247) {
    const yaksh248 = document.querySelector('.yaksh72');
    if (yaksh248) {
        setTimeout(() => {
            yaksh248.style.opacity = '0';
            setTimeout(() => {
                yaksh248.remove();
            }, 300);
        }, 3000);
    }
}

function yaksh249(yaksh250) {
    if (confirm('Are you sure you want to delete this connection?')) {
        fetch(`/connection/${yaksh250}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            }
        })
        .then(yaksh251 => yaksh251.json())
        .then(yaksh252 => {
            if (yaksh252.success) {
                window.location.reload();
            }
        })
        .catch(yaksh253 => {
            console.error('Error:', yaksh253);
        });
    }
}

setTimeout(yaksh246, 100);
