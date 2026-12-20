#pragma once
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
struct SDL_Window;
union SDL_Event;
#include "display_layout.h"
#include "frame_views.h"
void C3FeaturesInit(void);
bool C3SidebarEnabled(void);
void C3PrepareFrame(int drawable_w,int drawable_h,int *frame_w,int *frame_h);
int C3DrawFrame(uint8_t *dst,size_t pitch,const uint8_t *field,int frame_w,int frame_h,double alpha);
int C3PresentFrame(const uint8_t *field,int field_w,int field_h,int drawable_w,int drawable_h,SnesDesktopPresentSurface *out_surface);
void C3ComputeViewport(int frame_w,int frame_h,int drawable_w,int drawable_h,SnesDisplayViewport *viewport);
void C3AttachWindow(struct SDL_Window *window);
int C3WindowBaseWidth(int frame_w);
int C3WindowBaseHeight(void);
int C3HandleEvent(const union SDL_Event *event);
bool C3FrameBegin(uint32_t *inputs);
void C3FrameEnd(void);
void C3Haptic(int strength); /* 1 button, 2 hit; iOS bridge / no-op elsewhere */
