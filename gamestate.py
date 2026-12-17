try:
    import sys
    from pathlib import Path
    from tkinter import messagebox
    from typing import Optional
    import pygame as pg

    from band_images import blackjack, bust, push, shuffling, you_won
    from blackjack import Phase, hand_total, resolve_round
    from buttons import DealButton, HitButton, DoubleButton, StandButton
    from chips import Chip, PressedChip, select_chip
    from dealer import Dealer
    from loadImage import load_img
    from mobilecard import MobileCard
    from timer import Timer
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)


class GameState:
    """Manages Blackjack game state, round transitions, updates, and rendering."""

    def __init__(self, screen: pg.Surface):
        self.screen = screen
        self.running = True

        # Asset paths relative to project directory
        base_dir = Path(__file__).resolve().parent / "images"
        self.card_path = base_dir / "cards"
        self.buttons_path = base_dir / "buttons"
        self.chips_path = base_dir / "chips"
        self.bands_path = base_dir / "bands"

        # Movement & layout constants
        self.speed = 10
        self.angle = 0
        self.card_start_x = 530
        self.chip_start_x = 280
        self.chip_y = 280
        self.selected_chip_y = 230
        self.chips_values = [1, 5, 25, 50, 100, 500]

        # Core game objects & round state
        self.dealer = Dealer()
        self.dealer.shuffle_deck()
        self.phase = Phase.BETTING
        self.player_bank = 1000
        self.moneybet = 0
        self.player_hand: list[int] = []
        self.opponent_hand: list[int] = []
        self.mem_pressed_chips: list[int] = []
        self.deleted_chips: list[int] = []
        self.outcome: Optional[str] = None
        self.dealer_revealed = False
        self.is_double = False

        # Non-blocking timers (in milliseconds)
        self.dealer_timer = Timer(600)
        self.round_timer = Timer(2200)
        self.shuffle_timer = Timer(1200)

        # Sprite groups
        self.player_cards = pg.sprite.Group()
        self.opponent_cards = pg.sprite.Group()
        self.chips = pg.sprite.Group()
        self.pressed_chips = pg.sprite.Group()

        # Buttons
        self.dealbutton = DealButton(570, 460, self.buttons_path / "deal_button.png", (130, 90))
        self.hitbutton = HitButton(100, 300, self.buttons_path / "hit_button.png", (130, 90))
        self.standbutton = StandButton(1020, 300, self.buttons_path / "stand_button.png", (130, 90))
        self.doublebutton = DoubleButton(110, 450, self.buttons_path / "double_button.png", (100, 100))

        self.deal_button_group = pg.sprite.GroupSingle(self.dealbutton)
        self.action_buttons = pg.sprite.Group(self.hitbutton, self.standbutton, self.doublebutton)

        # Fonts for HUD & text banners
        self.hud_font = pg.font.Font(None, 52)
        self.score_font = pg.font.Font(None, 44)
        self.banner_font = pg.font.Font(None, 64)

        # Outcome & status banners
        banner_size = (420, 120)
        self.banners = {
            "YOU BLACKJACK": blackjack(self.bands_path / "blackjack.jpeg", banner_size),
            "YOU_WON": you_won(self.bands_path / "won.jpeg", banner_size),
            "BUST": bust(self.bands_path / "busted.jpeg", banner_size),
            "PUSH": push(self.bands_path / "push.jpeg", banner_size),
            "BOTH BLACKJACK": push(self.bands_path / "push.jpeg", banner_size),
        }
        self.shuffling_banner = shuffling(self.bands_path / "shuffling.jpeg", banner_size)

        # Initialize the betting table
        self.spawn_affordable_chips()

    # ------------------------------------------------------------------
    # Card & deck helpers
    # ------------------------------------------------------------------

    def get_card_path(self, suit_info: tuple[str, str]) -> Path:
        suit, filename = suit_info[0], suit_info[1] + ".png"
        return self.card_path / suit / filename

    def ensure_deck(self) -> None:
        """Reset and shuffle the deck when fewer than 25 cards remain."""
        if self.dealer.remaining_cards() < 25:
            self.dealer.reset_deck()
            self.dealer.shuffle_deck()
            self.shuffle_timer.activate()

    def give_card(self, who: str, face_down: bool = False) -> int:
        """Draw one card from the dealer, spawn its MobileCard sprite, and return its value."""
        self.ensure_deck()
        suit_info, val = self.dealer.assign_card()
        card_img_path = self.get_card_path(suit_info)

        if who == "opponent":
            target_x = self.card_start_x + len(self.opponent_cards) * 30
            if face_down:
                card = MobileCard(
                    (self.angle, self.speed),
                    self.card_path / "back.png",
                    (130, 110),
                    target_x,
                )
                card.front_image = load_img(card_img_path, (130, 110))
            else:
                card = MobileCard(
                    (self.angle, self.speed),
                    card_img_path,
                    (130, 110),
                    target_x,
                )
            card.rect.y = 80
            self.opponent_cards.add(card)
            return val

        target_x = self.card_start_x + len(self.player_cards) * 30
        card = MobileCard(
            (self.angle, self.speed),
            card_img_path,
            (130, 110),
            target_x,
            570,
        )
        card.rect.y = 570
        self.player_cards.add(card)
        return val

    def reveal_dealer_card(self) -> None:
        """Flip the dealer's hidden hole card face up."""
        for card in self.opponent_cards.sprites():
            if card.front_image is not None:
                card.image = card.front_image[0]
                card.front_image = None
        self.dealer_revealed = True

    def spawn_affordable_chips(self) -> None:
        """Spawn only the chips the player can currently afford at deterministic X slots."""
        self.chips.empty()
        self.deleted_chips.clear()

        for index, val in enumerate(self.chips_values):
            if self.player_bank >= val:
                chip_type = select_chip(index)
                chip = Chip(
                    (self.angle, self.speed),
                    self.chips_path / chip_type,
                    index,
                    self.chip_start_x + index * 120,
                    self.chip_y,
                )
                chip.rect.y = self.chip_y
                self.chips.add(chip)
            else:
                self.deleted_chips.append(val)

    # ------------------------------------------------------------------
    # Input handling
    # ------------------------------------------------------------------
    # Events on the mainloop
    def handle_event(self, event: pg.event.Event) -> None:
        if event.type != pg.MOUSEBUTTONUP:
            return

        if self.phase == Phase.BETTING:
            self._handle_betting_click(event.pos)
        elif self.phase == Phase.PLAYER_TURN:
            self._handle_player_turn_click()

    def _handle_betting_click(self, pos: tuple[int, int]) -> None:
        # 1. Check undo on the pressed-chip stack FIRST so clicks don't pass through
        #    to newly re-added chips sliding past x=40.
        undo_clicked = False
        for pressed_cps in reversed(self.pressed_chips.sprites()):
            if pressed_cps.rect.collidepoint(pos):
                undo_clicked = True
                returned = self.mem_pressed_chips.pop()
                self.player_bank += returned
                self.moneybet -= returned
                pressed_cps.kill()

                for index, val in enumerate(self.chips_values):
                    if self.player_bank >= val and val in self.deleted_chips:
                        chip_type = select_chip(index)
                        readd_chip = Chip(
                            (self.angle, self.speed),
                            self.chips_path / chip_type,
                            index,
                            self.chip_start_x + index * 120,
                            self.chip_y,
                        )
                        readd_chip.rect.y = self.chip_y
                        self.chips.add(readd_chip)
                        self.deleted_chips.remove(val)
                break

        # 2. Check betting chip selection (ignore chips still sliding in)
        if not undo_clicked:
            for cps in self.chips.sprites():
                if cps.rect.x != cps.reference:
                    continue
                chip_selected = cps.pressed()
                if chip_selected:
                    self.player_bank -= chip_selected
                    self.moneybet += chip_selected
                    self.mem_pressed_chips.append(chip_selected)

                    for sprite in list(self.chips.sprites()):
                        if self.player_bank < sprite.num_val:
                            if sprite.num_val not in self.deleted_chips:
                                self.deleted_chips.append(sprite.num_val)
                            sprite.kill()

                    chip_filename = select_chip(None, chip_selected)
                    pressedchip = PressedChip(self.chips_path / chip_filename, chip_selected)
                    pressedchip.rect.y = self.selected_chip_y + len(self.pressed_chips.sprites()) * 2
                    pressedchip.rect.x = 40
                    self.pressed_chips.add(pressedchip)
                    break

        # 3. Check Deal button
        if self.dealbutton.pressed():
            if self.moneybet == 0:
                messagebox.showwarning(title="No Bet Set", message="Set a bet before dealing.")
            else:
                self.start_round()

    def _handle_player_turn_click(self) -> None:
        # Wait until initial cards finish sliding before allowing hit/stand
        if not self._cards_settled(self.player_cards):
            return

        if self.hitbutton.pressed():
            self.player_hit()
        elif self.standbutton.pressed():
            self.player_stand()
        elif self.doublebutton.pressed():
            self.player_double()
        

    # ------------------------------------------------------------------
    # Round phase transitions
    # ------------------------------------------------------------------

    def start_round(self) -> None:
        """Transition BETTING -> PLAYER_TURN (or straight to ROUND_OVER on natural Blackjack)."""
        self.ensure_deck()
        self.chips.empty()
        self.pressed_chips.empty()
        self.mem_pressed_chips.clear()
        self.deleted_chips.clear()

        self.player_hand.clear()
        self.opponent_hand.clear()
        self.outcome = None
        self.dealer_revealed = False
        self.is_double = False

        # Deal initial 2 cards to player and opponent (dealer's first card face down)
        for i in range(2):
            self.player_hand.append(self.give_card("player"))
            self.opponent_hand.append(self.give_card("opponent", face_down=(i == 0)))

        # Check for immediate natural Blackjack
        player_bj = hand_total(self.player_hand) == 21
        dealer_bj = hand_total(self.opponent_hand) == 21
        if player_bj or dealer_bj:
            self.finish_round()
        else:
            self.phase = Phase.PLAYER_TURN

    """  Player actions """
    def player_hit(self) -> None:
        """Deal one card to the player and check for bust or 21."""
        self.player_hand.append(self.give_card("player"))
        total = hand_total(self.player_hand)

        if total > 21:
            self.finish_round()
        elif total == 21:
            self.start_dealer_turn()

    def player_stand(self) -> None:
        """End the player's turn and hand control to the dealer."""
        self.start_dealer_turn()

    def player_double(self) -> None:
        self.player_hand.append(self.give_card("player"))
        self.moneybet *= 2
        total = hand_total(self.player_hand)
        
        if total > 21:
            self.is_double = True
            self.finish_round()
        elif total == 21:
            self.is_double = True 
            self.action_buttons.remove(self.doublebutton)
            self.start_dealer_turn()
        self.is_double = True
        self.action_buttons.remove(self.doublebutton)
        self.start_dealer_turn()


    def start_dealer_turn(self) -> None:
        """Transition PLAYER_TURN -> DEALER_TURN and reveal the dealer's hole card."""
        self.phase = Phase.DEALER_TURN
        self.reveal_dealer_card()
        self.dealer_timer.activate()

    def dealer_round(self) -> None:
        """Per-frame dealer AI: draw until hand total reaches at least 17."""
        if not self._cards_settled(self.opponent_cards):
            return

        self.dealer_timer.update()
        if not self.dealer_timer.active:
            if hand_total(self.opponent_hand) < 17:
                self.opponent_hand.append(self.give_card("opponent"))
                self.dealer_timer.activate()
            else:
                self.finish_round()

    def finish_round(self) -> None:
        """Resolve the round once, pay out winnings, and transition to ROUND_OVER."""
        self.reveal_dealer_card()
        if self.is_double and sum(self.player_hand) < sum(self.opponent_hand) <= 21:
            self.moneybet -= int(self.moneybet / 2)
        outcome, payout = resolve_round(self.player_hand, self.opponent_hand, self.moneybet)
        self.outcome = outcome
        self.player_bank += payout
        self.phase = Phase.ROUND_OVER
        self.round_timer.activate()

        # If the doublebutton sprite was deleted during the rounds add it again to its group
        if len(self.action_buttons) == 2:
            self.action_buttons.add(self.doublebutton)

    def reset(self) -> None:
        """Reset table state and return to Phase.BETTING."""
        self.moneybet = 0
        self.outcome = None
        self.dealer_revealed = False
        self.player_hand.clear()
        self.opponent_hand.clear()
        self.mem_pressed_chips.clear()
        self.deleted_chips.clear()

        self.player_cards.empty()
        self.opponent_cards.empty()
        self.pressed_chips.empty()

        self.dealer_timer.deactivate()
        self.round_timer.deactivate()

        self.spawn_affordable_chips()
        self.phase = Phase.BETTING

    # ------------------------------------------------------------------
    # Per-frame update & rendering
    # ------------------------------------------------------------------

    @staticmethod
    def _cards_settled(group: pg.sprite.Group) -> bool:
        return all(card.rect.x == card.reference for card in group.sprites())

    def update(self) -> None:
        self.shuffle_timer.update()

        if self.phase == Phase.BETTING:
            self.deal_button_group.update()
            self.chips.update()
            self.pressed_chips.update()

        elif self.phase == Phase.PLAYER_TURN:
            self.opponent_cards.update()
            self.player_cards.update()
            self.action_buttons.update()

        elif self.phase == Phase.DEALER_TURN:
            self.opponent_cards.update()
            self.player_cards.update()
            self.dealer_round()

        elif self.phase == Phase.ROUND_OVER:
            self.opponent_cards.update()
            self.player_cards.update()
            self.round_timer.update()
            if not self.round_timer.active:
                if self.player_bank <= 0:
                    restart = messagebox.askyesno(
                        title="Out of Money",
                        message="You ran out of chips! Start a new game with $1000?",
                    )
                    if restart:
                        self.player_bank = 1000
                        self.reset()
                    else:
                        self.running = False
                else:
                    self.reset()

    def draw(self) -> None:
        # Phase-specific sprites
        if self.phase == Phase.BETTING:
            self.deal_button_group.draw(self.screen)
            self.chips.draw(self.screen)
            self.pressed_chips.draw(self.screen)
        else:
            self.opponent_cards.draw(self.screen)
            self.player_cards.draw(self.screen)
            if self.phase == Phase.PLAYER_TURN:
                self.action_buttons.draw(self.screen)

        # HUD texts
        self._draw_hud()

        # Banners
        if self.phase == Phase.ROUND_OVER and self.outcome:
            self._draw_outcome_banner(self.outcome)
        elif self.shuffle_timer.active:
            banner_img, banner_rect = self.shuffling_banner
            banner_rect.center = (self.screen.get_width() // 2, 350)
            self.screen.blit(banner_img, banner_rect)

    def _draw_hud(self) -> None:
        cards_surf = self.hud_font.render(
            f"Remaining cards: {self.dealer.remaining_cards()}", True, (255, 255, 255)
        )
        cards_rect = cards_surf.get_rect(topright=(1250, 20))
        self.screen.blit(cards_surf, cards_rect)

        bank_surf = self.hud_font.render(f"Bank: ${self.player_bank}", True, (255, 255, 255))
        bank_rect = bank_surf.get_rect(bottomleft=(30, 680))
        self.screen.blit(bank_surf, bank_rect)

        bet_surf = self.hud_font.render(f"Bet: ${self.moneybet}", True, (255, 215, 0))
        bet_rect = bet_surf.get_rect(bottomleft=(30, 625))
        self.screen.blit(bet_surf, bet_rect)

        if self.phase != Phase.BETTING:
            player_total = hand_total(self.player_hand)
            p_surf = self.score_font.render(f"Player: {player_total}", True, (255, 255, 255))
            p_rect = p_surf.get_rect(midright=(500, 625))
            self.screen.blit(p_surf, p_rect)

            if self.dealer_revealed:
                dealer_label = f"Dealer: {hand_total(self.opponent_hand)}"
            elif len(self.opponent_hand) >= 2:
                dealer_label = f"Dealer: {self.opponent_hand[1]} + ?"
            else:
                dealer_label = "Dealer: ?"
            d_surf = self.score_font.render(dealer_label, True, (255, 255, 255))
            d_rect = d_surf.get_rect(midright=(500, 135))
            self.screen.blit(d_surf, d_rect)

    def _draw_outcome_banner(self, outcome: str) -> None:
        center = (self.screen.get_width() // 2, 350)
        if outcome in self.banners:
            banner_img, banner_rect = self.banners[outcome]
            banner_rect.center = center
            self.screen.blit(banner_img, banner_rect)
            return

        # Styled text badge for outcomes without an image asset (LOSE, DEALER BLACKJACK)
        label_map = {
            "LOSE": ("DEALER WINS", (220, 50, 50)),
            "DEALER BLACKJACK": ("DEALER BLACKJACK", (220, 50, 50)),
        }
        text, color = label_map.get(outcome, (outcome, (255, 255, 255)))
        text_surf = self.banner_font.render(text, True, (255, 255, 255))
        badge_rect = pg.Rect(0, 0, text_surf.get_width() + 80, text_surf.get_height() + 40)
        badge_rect.center = center

        badge_surf = pg.Surface(badge_rect.size, pg.SRCALPHA)
        badge_surf.fill((*color, 220))
        pg.draw.rect(badge_surf, (255, 255, 255), badge_surf.get_rect(), width=3, border_radius=12)
        self.screen.blit(badge_surf, badge_rect)
        self.screen.blit(text_surf, text_surf.get_rect(center=center))
