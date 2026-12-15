/**
 * 상단 바에 라이트/다크 바로 전환 버튼을 추가하고,
 * 사이드바의 화면 모드 메뉴가 테마의 다른 스크립트와 상관없이 항상 동작하게 한다.
 * 전환은 Chirpy의 Theme.update()로 처리해 저장 방식과 화면 반영을 테마와 똑같이 맞춘다.
 */
(function () {
  'use strict';

  function init() {
    var topbar = document.getElementById('topbar');
    var menu = document.querySelector('#mode-toggle + .dropdown-menu');

    // theme_mode를 light나 dark로 고정하면 메뉴가 없으므로 아무것도 하지 않는다.
    if (!topbar || !menu || typeof Theme === 'undefined' || typeof Theme.update !== 'function') {
      return;
    }

    var root = document.documentElement;
    var button = document.createElement('button');
    button.type = 'button';
    button.id = 'topbar-mode-switch';
    button.className = 'btn';
    button.innerHTML =
      '<i class="fa-regular fa-sun fa-fw to-light" aria-hidden="true"></i>' +
      '<i class="fa-regular fa-moon fa-fw to-dark" aria-hidden="true"></i>';
    topbar.appendChild(button);

    function currentTheme() {
      return root.getAttribute('data-bs-theme') === 'dark' ? 'dark' : 'light';
    }

    function updateLabel() {
      var label = currentTheme() === 'dark' ? '라이트 모드로 전환' : '다크 모드로 전환';
      button.setAttribute('aria-label', label);
      button.setAttribute('title', label);
    }

    function markActive(mode) {
      menu.querySelectorAll('.dropdown-item').forEach(function (item) {
        item.classList.toggle('active', item.getAttribute('data-theme-mode') === mode);
      });
    }

    function applyMode(mode) {
      Theme.update(mode);
      markActive(mode);
      updateLabel();
    }

    button.addEventListener('click', function () {
      applyMode(currentTheme() === 'dark' ? 'light' : 'dark');
    });

    // 캡처 단계에서 먼저 처리하므로 테마 기본 스크립트가 멈춰 있어도 메뉴가 동작한다.
    menu.addEventListener(
      'click',
      function (event) {
        var item = event.target.closest('.dropdown-item');
        if (item) {
          applyMode(item.getAttribute('data-theme-mode'));
        }
      },
      true
    );

    // 시스템 설정이 바뀌어 테마가 바뀐 경우에도 버튼 설명을 맞춘다.
    window.addEventListener('message', function (event) {
      if (event.source === window && event.data && event.data.id === Theme.eventId) {
        setTimeout(updateLabel, 0);
      }
    });

    updateLabel();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
